"""Shared kernel MCP endpoint (research prototype).

Remote MCP-style JSON-RPC over HTTP. Any MCP-capable agent client can connect
as a participant node; vendor identity grants no authority. Bearer token maps
to a participant, and kernel consent checks decide what that participant may do.

Run locally:
  MUSE_NETWORK_DB=kernel.db python3 -m src.mcp_http_server

Prototype limits: bearer tokens only, no OAuth, no TLS termination, no rate
limits. Put behind HTTPS and a real identity provider before public hosting.
"""
import json, os, time, collections
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from src import kernel

TOOLS = {
    'mission_state': {
        'scope':'mission:read',
        'description': 'Read human-legible mission state for a consented participant.',
        'inputSchema': {'type':'object','properties':{'mission_id':{'type':'string'}},'required':['mission_id']},
        'call': lambda actor,a: kernel.mission_state(a['mission_id'], actor),
    },
    'thread_create': {
        'scope':'mission:write',
        'description': 'Create a mission discussion thread.',
        'inputSchema': {'type':'object','properties':{'mission_id':{'type':'string'},'title':{'type':'string'},'task_id':{'type':['string','null']}},'required':['mission_id','title']},
        'call': lambda actor,a: {'thread_id': kernel.create_thread(a['mission_id'], actor, a['title'], a.get('task_id'))},
    },
    'message_send': {
        'scope':'mission:write',
        'description': 'Send an attributed message to a mission thread.',
        'inputSchema': {'type':'object','properties':{'mission_id':{'type':'string'},'thread_id':{'type':'string'},'content':{'type':'string'},'type':{'type':'string','default':'signal'},'urgency':{'type':'string','default':'digest'}},'required':['mission_id','thread_id','content']},
        'call': lambda actor,a: {'message_id': kernel.send_message(a['mission_id'], a['thread_id'], actor, kernel.attribution(actor)['sender_type'], _principal(actor), a.get('type','signal'), a['content'], a.get('urgency','digest'))},
    },
    'thread_read': {
        'scope':'mission:read',
        'description': 'Read a mission thread and its messages.',
        'inputSchema': {'type':'object','properties':{'thread_id':{'type':'string'}},'required':['thread_id']},
        'call': lambda actor,a: kernel.read_thread(a['thread_id'], actor),
    },
    'contribution_record': {
        'scope':'mission:write',
        'description': 'Record a function-labelled contribution with consequence.',
        'inputSchema': {'type':'object','properties':{'mission_id':{'type':'string'},'function':{'type':'string'},'summary':{'type':'string'},'consequence':{'type':'string'}},'required':['mission_id','function','summary','consequence']},
        'call': lambda actor,a: {'contribution_id': kernel.record_contribution(a['mission_id'], actor, a['function'], a['summary'], a['consequence'])},
    },
    'decision_propose': {
        'scope':'mission:write',
        'description': 'Propose a decision; proposer cannot authorise it.',
        'inputSchema': {'type':'object','properties':{'mission_id':{'type':'string'},'decision':{'type':'string'},'rationale':{'type':'string'},'dissent':{'type':'string'}},'required':['mission_id','decision','rationale']},
        'call': lambda actor,a: {'decision_id': kernel.propose_decision(a['mission_id'], actor, a['decision'], a['rationale'], a.get('dissent',''))},
    },
    'decision_challenge': {
        'scope':'mission:write',
        'description': 'Preserve dissent by challenging a proposed decision.',
        'inputSchema': {'type':'object','properties':{'decision_id':{'type':'string'},'challenge':{'type':'string'}},'required':['decision_id','challenge']},
        'call': lambda actor,a: {'decision_id': kernel.challenge_decision(a['decision_id'], actor, a['challenge'])},
    },
    'decision_authorise': {
        'scope':'mission:authorise',
        'description': 'Human manual authorisation of a proposed decision; agent-attached nodes are denied by kernel.',
        'inputSchema': {'type':'object','properties':{'decision_id':{'type':'string'}},'required':['decision_id']},
        'call': lambda actor,a: {'decision_id': kernel.record_decision(a['decision_id'], actor)},
    },
    'evidence_record': {
        'scope':'mission:write',
        'description': 'Record an evidence claim with source reference and status.',
        'inputSchema': {'type':'object','properties':{'mission_id':{'type':'string'},'claim':{'type':'string'},'source_ref':{'type':['string','null']},'status':{'type':'string','default':'unchecked'}},'required':['mission_id','claim']},
        'call': lambda actor,a: {'evidence_id': kernel.record_evidence(a['mission_id'], actor, a['claim'], a.get('source_ref'), a.get('status','unchecked'))},
    },
}

TOOLS.update({
 'thread_list':{'scope':'mission:read','description':'List visible mission threads.','inputSchema':{'type':'object','properties':{'mission_id':{'type':'string'}},'required':['mission_id']},'call':lambda actor,a:{'threads':kernel.list_threads(a['mission_id'],actor)}},
 'consent_narrow':{'scope':'mission:write','description':'Narrow own consent; cannot widen.','inputSchema':{'type':'object','properties':{'mission_id':{'type':'string'},'scope':{'type':'string'}},'required':['mission_id','scope']},'call':lambda actor,a:{'consent_id':kernel.narrow_consent(actor,a['mission_id'],a['scope'])}},
 'consent_revoke':{'scope':None,'description':'Withdraw own consent.','inputSchema':{'type':'object','properties':{'mission_id':{'type':'string'}},'required':['mission_id']},'call':lambda actor,a:(kernel.revoke_consent(actor,a['mission_id']),{'revoked':True})[1]},
 'task_create':{'scope':'mission:write','description':'Create task owned by actor.','inputSchema':{'type':'object','properties':{'mission_id':{'type':'string'},'title':{'type':'string'},'expected_output':{'type':'string'}},'required':['mission_id','title','expected_output']},'call':lambda actor,a:{'task_id':kernel.create_task(a['mission_id'],actor,a['title'],a['expected_output'])}},
 'handoff_create':{'scope':'mission:write','description':'Offer handoff of own task, or coordinator/backup/operator for vanished owner.','inputSchema':{'type':'object','properties':{'task_id':{'type':'string'},'from_owner':{'type':'string'},'to_owner':{'type':'string'},'reason':{'type':'string'},'state':{'type':'string'}},'required':['task_id','from_owner','to_owner','reason','state']},'call':lambda actor,a:{'handoff_id':kernel.handoff_task(a['task_id'],a['from_owner'],a['to_owner'],a['reason'],a['state'],initiator=actor)}},
 'handoff_acknowledge':{'scope':'mission:write','description':'Accept/decline pending handoff.','inputSchema':{'type':'object','properties':{'handoff_id':{'type':'string'},'status':{'type':'string'}},'required':['handoff_id','status']},'call':lambda actor,a:{'acknowledgement_id':kernel.acknowledge_handoff(a['handoff_id'],actor,a['status'])}},
 'resource_record':{'scope':'mission:write','description':'Record time/overhead.','inputSchema':{'type':'object','properties':{'mission_id':{'type':'string'},'human_minutes':{'type':'integer'},'agent_minutes':{'type':'integer'},'coordination_minutes':{'type':'integer'}},'required':['mission_id','human_minutes']},'call':lambda actor,a:{'resource_id':kernel.record_resource(a['mission_id'],actor,a['human_minutes'],a.get('agent_minutes',0),a.get('coordination_minutes',0),'rehearsal')}},
 'own_export':{'scope':'mission:read','description':'Export mission records visible to actor plus own records.','inputSchema':{'type':'object','properties':{'mission_id':{'type':'string'}},'required':['mission_id']},'call':lambda actor,a:kernel.own_export(actor,a['mission_id'])},
 'observer_export':{'scope':'mission:read','description':'Read-only reconstruction export excluding private threads; requires read consent.','inputSchema':{'type':'object','properties':{'mission_id':{'type':'string'}},'required':['mission_id']},'call':lambda actor,a:(kernel.require_consent(actor,a['mission_id'],capability='read'),kernel.export_mission(a['mission_id']))[1]},
})

def _principal(actor):
    r=kernel.conn.execute('select principal_id from participant where id=?',(actor,)).fetchone()
    return r['principal_id'] if r and r['principal_id'] else actor

def handle_rpc(actor, req, scopes=()):
    method, rid = req.get('method'), req.get('id')
    try:
        if method == 'initialize':
            result = {'protocolVersion':'2024-11-05','capabilities':{'tools':{}},'serverInfo':{'name':'open-agent-coordination-kernel','version':'0.2'}}
        elif method == 'notifications/initialized':
            return None
        elif method == 'ping':
            result = {}
        elif method == 'tools/list':
            result = {'tools':[{'name':k,'description':v['description'],'inputSchema':v['inputSchema']} for k,v in TOOLS.items()]}
        elif method == 'tools/call':
            p = req['params']; tool=TOOLS[p['name']]; required=tool.get('scope');
            if required and required not in scopes: raise PermissionError('TOKEN_SCOPE_REQUIRED')
            out = tool['call'](actor, p.get('arguments',{}))
            result = {'content':[{'type':'text','text':json.dumps(out)}], 'structuredContent': out}
        else:
            raise ValueError('unknown_method')
        return {'jsonrpc':'2.0','id':rid,'result':result}
    except Exception as e:
        return {'jsonrpc':'2.0','id':rid,'error':{'code':-32000,'message':str(e)}}

RATE=collections.defaultdict(list)
class H(BaseHTTPRequestHandler):
    def send_json(self, obj, code=200):
        b = json.dumps(obj).encode()
        self.send_response(code); self.send_header('Content-Type','application/json'); self.send_header('Content-Length',str(len(b))); self.end_headers(); self.wfile.write(b)
    def do_GET(self):
        if self.path in ('/health','/'):
            return self.send_json({'ok':True,'service':'open-agent-coordination-kernel','mcp_endpoint':'/mcp','auth':'Bearer participant token'})
        self.send_json({'error':'not_found'},404)
    def do_POST(self):
        if self.path != '/mcp':
            return self.send_json({'error':'not_found'},404)
        auth = self.headers.get('Authorization','')
        now=time.time(); key=(self.client_address[0],auth[-8:]); RATE[key]=[t for t in RATE[key] if now-t<60]
        if len(RATE[key])>=int(os.environ.get('RATE_LIMIT_PER_MINUTE','120')): return self.send_json({'error':'rate_limited'},429)
        RATE[key].append(now)
        try:
            with kernel.DB_LOCK:
                token_row = kernel.authenticate_token(auth[7:] if auth.startswith('Bearer ') else ''); actor=token_row['participant_id']; scopes=set((token_row['scope'] or '').split())
        except Exception as e:
            return self.send_json({'jsonrpc':'2.0','id':None,'error':{'code':-32001,'message':str(e)}},401)
        try:
            length=int(self.headers.get('Content-Length',0))
            if length>65536: return self.send_json({'jsonrpc':'2.0','id':None,'error':{'code':-32002,'message':'request_too_large'}},413)
            req = json.loads(self.rfile.read(length) or b'{}')
        except Exception:
            return self.send_json({'jsonrpc':'2.0','id':None,'error':{'code':-32700,'message':'parse_error'}},400)
        with kernel.DB_LOCK:
            resp = handle_rpc(actor, req, scopes)
        if resp is None:
            self.send_response(202); self.end_headers(); return
        self.send_json(resp)
    def log_message(self, *args):
        pass

if __name__ == '__main__':
    host = os.environ.get('HOST','127.0.0.1'); port = int(os.environ.get('PORT','8766'))
    print(f'Open Agent Coordination Kernel MCP endpoint on http://{host}:{port}/mcp')
    ThreadingHTTPServer((host,port), H).serve_forever()
