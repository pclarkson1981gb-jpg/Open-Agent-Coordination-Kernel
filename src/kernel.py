import sqlite3, uuid, json, datetime, os, hashlib, secrets, threading
DB_LOCK=threading.RLock()
DB=os.environ.get('MUSE_NETWORK_DB','muse_network.db')
conn=sqlite3.connect(DB,check_same_thread=False); conn.row_factory=sqlite3.Row
conn.executescript('''
create table if not exists participant(id text primary key,name text,role text);
create table if not exists mission(id text primary key,beneficiary text,problem text,outcome text,stop_conditions text,success_criteria text,status text);
create table if not exists consent(id text primary key,participant_id text,mission_id text,scope text,external_allowed int,revoked int default 0);
create table if not exists task(id text primary key,mission_id text,owner_id text,title text,expected_output text,status text);
create table if not exists contribution(id text primary key,mission_id text,author_id text,function text,summary text,consequence text);
create table if not exists decision(id text primary key,mission_id text,decision text,rationale text,dissent text,authorised_by text,status text);
create table if not exists resource_record(id text primary key,mission_id text,participant_id text,human_minutes int,muse_minutes int,coordination_minutes int,activity_class text);
create table if not exists evidence(id text primary key,mission_id text,claim text,source_ref text,status text,checked_by text);
create table if not exists outcome(id text primary key,mission_id text,deliverable_ref text,beneficiary_review text,evaluator_review text,next_decision text);
create table if not exists event(id text primary key,mission_id text,actor_id text,command text,payload text,created_at text);
create table if not exists api_token(id text primary key,participant_id text,token_hash text,scope text,revoked int default 0,created_at text);
create table if not exists idempotency(key text,actor_id text,command text,request_hash text,response text,primary key(key,actor_id,command));
''')
def _ensure_column(table,column,definition):
    cols=[r[1] for r in conn.execute(f'pragma table_info({table})')]
    if column not in cols: conn.execute(f'alter table {table} add column {column} {definition}')
_ensure_column('participant','principal_id','text')
_ensure_column('participant','agent_id','text')
_ensure_column('participant','kind','text')
_ensure_column('api_token','expires_at','text')
_ensure_column('contribution','principal_id','text')
_ensure_column('contribution','agent_id','text')
_ensure_column('contribution','sender_type','text')
_ensure_column('api_token','agent_id','text')
_ensure_column('decision','proposer_principal_id','text')
_ensure_column('decision','authoriser_principal_id','text')
conn.execute('create table if not exists agent_attachment(id text primary key,participant_id text,principal_id text,agent_id text,status text,started_at text,ended_at text)')
conn.commit()
def uid(): return str(uuid.uuid4())
def event(mid,actor,cmd,payload):
    conn.execute('insert into event values(?,?,?,?,?,?)',(uid(),mid,actor,cmd,json.dumps(payload),datetime.datetime.now(datetime.timezone.utc).isoformat())); conn.commit()
def require_consent(pid,mid,external=False,capability='write'):
    r=conn.execute('select * from consent where participant_id=? and mission_id=? and revoked=0',(pid,mid)).fetchone()
    if not r: raise PermissionError('CONSENT_REQUIRED')
    scopes=set((r['scope'] or '').split())
    if capability and capability not in scopes and 'mission' not in scopes: raise PermissionError('CONSENT_SCOPE_REQUIRED')
    if external and not r['external_allowed']: raise PermissionError('EXTERNAL_ACTION_NOT_ALLOWED')
    return dict(r)
def add_participant(name,role,principal_id=None,agent_id=None,kind='human_agent_pair'):
    # Participant = node: a human-agent pairing. Human principal and agent are
    # separate identities; manual/no-agent nodes use agent_id=None.
    i=uid(); principal_id=principal_id or i; conn.execute('insert into participant(id,name,role,principal_id,agent_id,kind) values(?,?,?,?,?,?)',(i,name,role,principal_id,agent_id,kind)); conn.execute('insert into agent_attachment values(?,?,?,?,?,?,?)',(uid(),i,principal_id,agent_id,'active',datetime.datetime.now(datetime.timezone.utc).isoformat(),None)); conn.commit(); return i
def create_mission(beneficiary,problem,outcome,stop,success):
    if not all([beneficiary,problem,outcome,stop,success]): raise ValueError('MISSION_FIELDS_REQUIRED')
    i=uid(); conn.execute('insert into mission values(?,?,?,?,?,?,?)',(i,beneficiary,problem,outcome,stop,success,'active')); conn.commit(); event(i,'system','mission.create',{}); return i
def grant_consent(pid,mid,scope='read write',external=False):
    conn.execute('update consent set revoked=1 where participant_id=? and mission_id=?',(pid,mid)); i=uid(); conn.execute('insert into consent values(?,?,?,?,?,0)',(i,pid,mid,scope,1 if external else 0)); conn.commit(); event(mid,pid,'consent.grant',{'scope':scope}); return i
def narrow_consent(pid,mid,scope):
    cur=require_consent(pid,mid,capability=None); old=set((cur['scope'] or '').split()); new=set(scope.split())
    if not new<=old: raise PermissionError('CONSENT_CANNOT_WIDEN')
    return grant_consent(pid,mid,' '.join(sorted(new)),bool(cur['external_allowed']))
def revoke_consent(pid,mid):
    conn.execute('update consent set revoked=1 where participant_id=? and mission_id=?',(pid,mid)); conn.commit(); event(mid,pid,'consent.revoke',{})
def create_task(mid,owner,title,expected):
    require_consent(owner,mid); i=uid(); conn.execute('insert into task values(?,?,?,?,?,?)',(i,mid,owner,title,expected,'open')); conn.commit(); event(mid,owner,'task.create',{'task':i}); return i
def claim_task(tid,pid):
    t=conn.execute('select * from task where id=?',(tid,)).fetchone(); require_consent(pid,t['mission_id'])
    conn.execute('update task set owner_id=?,status=? where id=?',(pid,'claimed',tid)); conn.commit(); return dict(conn.execute('select * from task where id=?',(tid,)).fetchone())
def attribution(pid):
    r=conn.execute('select principal_id,agent_id,kind from participant where id=?',(pid,)).fetchone()
    if not r: return {'principal_id':pid,'agent_id':None,'sender_type':'manual'}
    return {'principal_id':r['principal_id'] or pid,'agent_id':r['agent_id'],'sender_type':'agent' if r['agent_id'] else 'manual'}
def record_contribution(mid,author,function,summary,consequence):
    require_consent(author,mid)
    if function not in ['need_cost','evidence','alternatives','integration','verification','other']: raise ValueError('BAD_FUNCTION')
    i=uid(); at=attribution(author); conn.execute('insert into contribution(id,mission_id,author_id,function,summary,consequence,principal_id,agent_id,sender_type) values(?,?,?,?,?,?,?,?,?)',(i,mid,author,function,summary,consequence,at['principal_id'],at['agent_id'],at['sender_type'])); conn.commit(); event(mid,author,'contribution.record',{'id':i}); return i
def propose_decision(mid,author,decision,rationale,dissent=''):
    require_consent(author,mid); i=uid(); conn.execute('insert into decision(id,mission_id,decision,rationale,dissent,authorised_by,status,proposer_principal_id) values(?,?,?,?,?,?,?,?)',(i,mid,decision,rationale,dissent,None,'proposed',attribution(author)['principal_id'])); conn.commit(); event(mid,author,'decision.propose',{'id':i}); return i
def record_evidence(mid,author,claim,source,status='unchecked'):
    require_consent(author,mid); i=uid(); conn.execute('insert into evidence values(?,?,?,?,?,?)',(i,mid,claim,source,status,None if status=='unchecked' else author)); conn.commit(); event(mid,author,'evidence.record',{'id':i}); return i
def record_resource(mid,pid,human,muse,coord,activity):
    require_consent(pid,mid); i=uid(); conn.execute('insert into resource_record values(?,?,?,?,?,?,?)',(i,mid,pid,human,muse,coord,activity)); conn.commit(); event(mid,pid,'resource.record',{'id':i}); return i
def export_mission(mid,include_private=False):
    out={}
    for t in ['mission','task','contribution','decision','resource_record','evidence','outcome','event','consent','thread','message','handoff']:
        q=f"select * from {t} where {'id' if t=='mission' else 'mission_id'}=?"
        out[t]=[dict(r) for r in conn.execute(q,(mid,))]
    if not include_private:
        private={t['id'] for t in out['thread'] if t['visibility']=='private'}
        out['thread']=[t for t in out['thread'] if t['id'] not in private]
        out['message']=[m for m in out['message'] if m['thread_id'] not in private]
    pids={r['participant_id'] for r in out['consent']}
    out['participant']=[dict(r) for r in conn.execute('select * from participant') if r['id'] in pids]
    out['acknowledgement']=[dict(r) for r in conn.execute('select a.* from acknowledgement a join handoff h on a.handoff_id=h.id where h.mission_id=?',(mid,))]
    out['agent_attachment']=[dict(r) for r in conn.execute('select * from agent_attachment') if r['participant_id'] in pids]
    out['assignment_history']=[dict(r) for r in conn.execute('select ah.* from assignment_history ah join task t on ah.task_id=t.id where t.mission_id=?',(mid,))]
    total=sum(r['human_minutes'] for r in out['resource_record']); coord=sum(r['coordination_minutes'] for r in out['resource_record'])
    out['coordination_overhead_ratio']=(coord/total if total else None)
    return out
def own_export(pid,mid):
    require_consent(pid,mid,capability='read'); exp=export_mission(mid)
    own={k:[r for r in v if isinstance(r,dict) and pid in (r.get('participant_id'),r.get('author_id'),r.get('sender_id'),r.get('owner_id'),r.get('from_owner'),r.get('to_owner'))] for k,v in exp.items() if isinstance(v,list)}
    return {'mission':exp['mission'],'decision_context':exp['decision'],'own':own}
def list_threads(mid,actor):
    require_consent(actor,mid,capability='read')
    return [dict(r) for r in conn.execute('select * from thread where mission_id=?',(mid,)) if r['visibility']=='mission' or r['creator_id']==actor]


def _hash(x): return hashlib.sha256(x.encode()).hexdigest()
def issue_token(pid,scope='mission:read mission:write',ttl_seconds=3600,allow_no_expiry=False):
    if not ttl_seconds and not allow_no_expiry: raise ValueError('TOKEN_EXPIRY_REQUIRED')
    token='mn_'+secrets.token_urlsafe(32); now=datetime.datetime.now(datetime.timezone.utc)
    expires=(now+datetime.timedelta(seconds=ttl_seconds)).isoformat() if ttl_seconds else None
    agent_id=attribution(pid)['agent_id'] if 'attribution' in globals() else None
    conn.execute('insert into api_token(id,participant_id,token_hash,scope,revoked,created_at,expires_at,agent_id) values(?,?,?,?,0,?,?,?)',(uid(),pid,_hash(token),scope,now.isoformat(),expires,agent_id)); conn.commit(); return token
def authenticate_token(token,required_scope=None):
    if not token: raise PermissionError('AUTH_REQUIRED')
    r=conn.execute('select * from api_token where token_hash=? and revoked=0',(_hash(token),)).fetchone()
    if not r: raise PermissionError('AUTH_INVALID')
    if r['expires_at'] and datetime.datetime.fromisoformat(r['expires_at'])<=datetime.datetime.now(datetime.timezone.utc): raise PermissionError('AUTH_EXPIRED')
    scopes=set((r['scope'] or '').split());
    if required_scope and required_scope not in scopes: raise PermissionError('TOKEN_SCOPE_REQUIRED')
    current=attribution(r['participant_id'])['agent_id']
    if r['agent_id']!=current: raise PermissionError('AGENT_ATTACHMENT_REVOKED')
    return dict(r)
def authenticate(token,required_scope=None): return authenticate_token(token,required_scope)['participant_id']
def revoke_token(token):
    conn.execute('update api_token set revoked=1 where token_hash=?',(_hash(token),)); conn.commit()
def idempotent(actor,command,key,payload,fn):
    if not key: return fn()
    rh=_hash(json.dumps(payload,sort_keys=True))
    r=conn.execute('select * from idempotency where key=? and actor_id=? and command=?',(key,actor,command)).fetchone()
    if r:
        if r['request_hash']!=rh: raise ValueError('IDEMPOTENCY_KEY_REUSED_WITH_DIFFERENT_PAYLOAD')
        return json.loads(r['response'])
    out=fn(); conn.execute('insert into idempotency values(?,?,?,?,?)',(key,actor,command,rh,json.dumps(out))); conn.commit(); return out

# Thin communication/decision layer per outside review: operational legibility, not new substrate.
conn.executescript('''
create table if not exists thread(id text primary key,mission_id text,task_id text,title text,visibility text);
create table if not exists message(id text primary key,mission_id text,thread_id text,sender_id text,sender_type text,principal_id text,type text,content text,urgency text,visibility text,created_at text);
create table if not exists handoff(id text primary key,mission_id text,task_id text,from_owner text,to_owner text,reason text,state text,questions text,status text);
create table if not exists acknowledgement(id text primary key,handoff_id text,participant_id text,status text,note text);
create table if not exists assignment_history(id text primary key,task_id text,from_owner text,to_owner text,reason text,created_at text);
'''); _ensure_column('thread','creator_id','text'); _ensure_column('message','agent_id','text'); conn.commit()
def create_thread(mid,actor,title,task_id=None,visibility='mission'):
    require_consent(actor,mid)
    if visibility not in ('mission','private'): raise ValueError('BAD_VISIBILITY')
    if task_id:
        t=conn.execute('select * from task where id=?',(task_id,)).fetchone()
        if not t or t['mission_id']!=mid: raise PermissionError('TASK_MISSION_MISMATCH')
    i=uid(); conn.execute('insert into thread(id,mission_id,task_id,title,visibility,creator_id) values(?,?,?,?,?,?)',(i,mid,task_id,title,visibility,actor)); conn.commit(); return i
def _thread_for_actor(thread_id,actor,mid=None,capability='read'):
    th=conn.execute('select * from thread where id=?',(thread_id,)).fetchone()
    if not th: raise ValueError('THREAD_NOT_FOUND')
    if mid is not None and th['mission_id']!=mid: raise PermissionError('THREAD_MISSION_MISMATCH')
    require_consent(actor,th['mission_id'],capability=capability)
    if th['visibility']=='private' and th['creator_id']!=actor: raise PermissionError('THREAD_PRIVATE')
    if th['visibility'] not in ('mission','private'): raise PermissionError('THREAD_VISIBILITY_DENIED')
    return th
def send_message(mid,thread_id,sender,sender_type,principal,typ,content,urgency='digest',visibility='mission'):
    th=_thread_for_actor(thread_id,sender,mid,capability='write')
    i=uid(); at=attribution(sender); conn.execute('insert into message(id,mission_id,thread_id,sender_id,sender_type,principal_id,type,content,urgency,visibility,created_at,agent_id) values(?,?,?,?,?,?,?,?,?,?,?,?)',(i,mid,thread_id,sender,at['sender_type'],at['principal_id'],typ,content,urgency,th['visibility'],datetime.datetime.now(datetime.timezone.utc).isoformat(),at['agent_id'])); conn.commit(); event(mid,sender,'message.send',{'id':i,'thread':thread_id}); return i
def read_thread(thread_id,actor):
    th=_thread_for_actor(thread_id,actor)
    return {'thread':dict(th),'messages':[dict(r) for r in conn.execute('select * from message where thread_id=? and mission_id=? order by created_at',(thread_id,th['mission_id']))]}
def handoff_task(task_id,from_owner,to_owner,reason,state,questions='',initiator=None):
    t=conn.execute('select * from task where id=?',(task_id,)).fetchone(); initiator=initiator or from_owner
    if t['owner_id']!=from_owner: raise PermissionError('HANDOFF_OWNER_MISMATCH')
    role=(conn.execute('select role from participant where id=?',(initiator,)).fetchone() or [None])[0]
    if initiator!=from_owner and role not in ('coordinator','backup','operator','observer'): raise PermissionError('HANDOFF_INITIATOR_NOT_ALLOWED')
    require_consent(initiator,t['mission_id']); require_consent(to_owner,t['mission_id'])
    i=uid(); conn.execute('insert into handoff values(?,?,?,?,?,?,?,?,?)',(i,t['mission_id'],task_id,from_owner,to_owner,reason,state,questions,'pending')); conn.commit(); event(t['mission_id'],initiator,'handoff.create',{'handoff':i,'from':from_owner,'to':to_owner}); return i
def acknowledge_handoff(hid,actor,status,note=''):
    h=conn.execute('select * from handoff where id=?',(hid,)).fetchone()
    if actor!=h['to_owner']: raise PermissionError('ONLY_RECEIVER_CAN_ACK')
    if h['status']!='pending': raise PermissionError('HANDOFF_NOT_PENDING')
    require_consent(actor,h['mission_id'])
    t=conn.execute('select * from task where id=?',(h['task_id'],)).fetchone()
    if t['owner_id']!=h['from_owner']: raise PermissionError('HANDOFF_OWNER_CHANGED')
    if status not in ['accepted','declined','clarification']: raise ValueError('BAD_ACK')
    i=uid(); conn.execute('insert into acknowledgement values(?,?,?,?,?)',(i,hid,actor,status,note))
    conn.execute('update handoff set status=? where id=?',('pending' if status=='clarification' else status,hid))
    if status=='accepted':
        conn.execute('update task set owner_id=?,status=? where id=?',(actor,'claimed',h['task_id']))
        conn.execute('insert into assignment_history values(?,?,?,?,?,?)',(uid(),h['task_id'],h['from_owner'],actor,h['reason'],datetime.datetime.now(datetime.timezone.utc).isoformat()))
    conn.commit(); event(h['mission_id'],actor,'handoff.acknowledge',{'handoff':hid,'status':status}); return i
def challenge_decision(decision_id,actor,challenge):
    d=conn.execute('select * from decision where id=?',(decision_id,)).fetchone(); require_consent(actor,d['mission_id'])
    new_dissent=(d['dissent']+'\n' if d['dissent'] else '')+f"CHALLENGE by {actor}: {challenge}"
    conn.execute('update decision set dissent=? where id=?',(new_dissent,decision_id)); conn.commit(); event(d['mission_id'],actor,'decision.challenge',{'decision':decision_id}); return decision_id
def record_decision(decision_id,authoriser):
    d=conn.execute('select * from decision where id=?',(decision_id,)).fetchone()
    if not d: raise ValueError('DECISION_NOT_FOUND')
    if d['status']!='proposed': raise PermissionError('DECISION_NOT_PROPOSED')
    require_consent(authoriser,d['mission_id'],capability='authorise')
    at=attribution(authoriser)
    if at['agent_id'] is not None: raise PermissionError('HUMAN_AUTHORISER_REQUIRED')
    proposer_principal=d['proposer_principal_id'] or (attribution(d['authorised_by'])['principal_id'] if d['authorised_by'] else None)
    if at['principal_id']==proposer_principal: raise PermissionError('PROPOSER_CANNOT_AUTHORISE_OWN_DECISION')
    conn.execute('update decision set status=?,authorised_by=?,authoriser_principal_id=? where id=?',('approved',authoriser,at['principal_id'],decision_id)); conn.commit(); event(d['mission_id'],authoriser,'decision.record',{'decision':decision_id,'principal_id':at['principal_id']}); return decision_id
def replace_agent(pid,new_agent_id):
    # Human principal/participant/consent/history persist; agent attachment is replaceable.
    at=attribution(pid); now=datetime.datetime.now(datetime.timezone.utc).isoformat()
    conn.execute("update agent_attachment set status='revoked',ended_at=? where participant_id=? and status='active'",(now,pid))
    conn.execute('update api_token set revoked=1 where participant_id=?',(pid,))
    conn.execute('update participant set agent_id=?,kind=? where id=?',(new_agent_id,'human_agent_pair' if new_agent_id else 'manual',pid))
    conn.execute('insert into agent_attachment values(?,?,?,?,?,?,?)',(uid(),pid,at['principal_id'],new_agent_id,'active',now,None)); conn.commit(); return pid
def mission_state(mid,actor=None):
    if actor: require_consent(actor,mid,capability='read')
    exp=export_mission(mid); m=exp['mission'][0]
    names={p['id']:p['name'] for p in exp['participant']}
    active={r['participant_id'] for r in exp['consent'] if not r['revoked']}
    for t in exp['task']: t['owner_name']=names.get(t['owner_id']); t['owner_withdrawn']=t['owner_id'] not in active
    return {
      'next_action': next((t['title'] for t in exp['task'] if t['status'] in ('open','claimed','blocked')), None),
      'authority_limits':'Agents propose; distinct manual human authorises; silence is not consent.',
      'goal':m['outcome'],'problem':m['problem'],'status':m['status'],
      'tasks':exp['task'],'decisions':exp['decision'],'evidence':exp['evidence'],
      'disputed':[d for d in exp['decision'] if d['dissent']],
      'pending_handoffs':[dict(r) for r in conn.execute("select * from handoff where mission_id=? and status='pending'",(mid,))],
      'coordination_overhead_ratio':exp['coordination_overhead_ratio'],
      'needs_attention':[t for t in exp['task'] if t['status'] in ('open','blocked')]+[d for d in exp['decision'] if d['status']=='proposed']
    }
