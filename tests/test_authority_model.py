import os, tempfile, subprocess, sys, json, time, urllib.request, urllib.error
os.environ['MUSE_NETWORK_DB']=tempfile.mktemp(suffix='.db')
from src import kernel

mission=kernel.create_mission('Internal rehearsal','Authority across mixed agents','Attribution and consent survive','Stop on impersonation','Five nodes act only within consent/scope')
nodes=[]
for name,agent in [('Human A + Muse','muse:a'),('Human B + ChatGPT','chatgpt:b'),('Human C + Claude','claude:c'),('Human D manual',None),('Human E + local agent','local:e')]:
    pid=kernel.add_participant(name,'node',principal_id='human:'+name.split()[1].lower(),agent_id=agent,kind='human_agent_pair' if agent else 'manual')
    kernel.grant_consent(pid,mission); nodes.append(pid)
tokens={pid:kernel.issue_token(pid) for pid in nodes}
read_only=kernel.issue_token(nodes[0],scope='mission:read')
expired=kernel.issue_token(nodes[1],ttl_seconds=-1)
env=dict(os.environ,PORT='18768',HOST='127.0.0.1')
proc=subprocess.Popen([sys.executable,'-m','src.mcp_http_server'],env=env,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True)
try:
    for _ in range(50):
        try:
            urllib.request.urlopen('http://127.0.0.1:18768/health',timeout=1); break
        except Exception: time.sleep(.1)
    def rpc_token(token,method,params=None):
        body=json.dumps({'jsonrpc':'2.0','id':1,'method':method,'params':params or {}}).encode()
        req=urllib.request.Request('http://127.0.0.1:18768/mcp',data=body,headers={'Content-Type':'application/json','Authorization':'Bearer '+token})
        try:
            with urllib.request.urlopen(req,timeout=5) as r: return r.status,json.load(r)
        except urllib.error.HTTPError as e: return e.code,json.load(e)
    def rpc(pid,method,params=None): return rpc_token(tokens[pid],method,params)[1]
    thread=rpc(nodes[3],'tools/call',{'name':'thread_create','arguments':{'mission_id':mission,'title':'Authority rehearsal'}})['result']['structuredContent']['thread_id']
    for pid in nodes:
        out=rpc(pid,'tools/call',{'name':'message_send','arguments':{'mission_id':mission,'thread_id':thread,'content':f'node {pid} present'}})
        assert 'result' in out,out
    messages=rpc(nodes[0],'tools/call',{'name':'thread_read','arguments':{'thread_id':thread}})['result']['structuredContent']['messages']
    assert [m['sender_type'] for m in messages]==['agent','agent','agent','manual','agent'],messages
    assert [m['agent_id'] for m in messages]==['muse:a','chatgpt:b','claude:c',None,'local:e'],messages
    assert len({m['principal_id'] for m in messages})==5
    # Read-only scope can read but cannot post through HTTP.
    assert 'result' in rpc_token(read_only,'tools/call',{'name':'thread_read','arguments':{'thread_id':thread}})[1]
    denied=rpc_token(read_only,'tools/call',{'name':'message_send','arguments':{'mission_id':mission,'thread_id':thread,'content':'no'}})[1]
    assert 'TOKEN_SCOPE_REQUIRED' in denied['error']['message'],denied
    # Expired token denied through HTTP.
    code,body=rpc_token(expired,'tools/list'); assert code==401 and 'AUTH_EXPIRED' in body['error']['message'],(code,body)
    # Oversized request denied through HTTP.
    big=json.dumps({'jsonrpc':'2.0','id':1,'method':'tools/call','params':{'name':'message_send','arguments':{'mission_id':mission,'thread_id':thread,'content':'x'*70000}}}).encode()
    req=urllib.request.Request('http://127.0.0.1:18768/mcp',data=big,headers={'Content-Type':'application/json','Authorization':'Bearer '+tokens[nodes[0]]})
    try:
        urllib.request.urlopen(req,timeout=5); raise AssertionError('oversized accepted')
    except urllib.error.HTTPError as e: assert e.code==413
    # Contribution attribution preserves manual vs agent.
    rpc(nodes[3],'tools/call',{'name':'contribution_record','arguments':{'mission_id':mission,'function':'evidence','summary':'manual note','consequence':'tests attribution'}})
    exp=kernel.export_mission(mission); assert exp['contribution'][-1]['sender_type']=='manual' and exp['contribution'][-1]['agent_id'] is None
    # Proposer cannot authorise own decision; another node can challenge.
    decision=rpc(nodes[0],'tools/call',{'name':'decision_propose','arguments':{'mission_id':mission,'decision':'Use digest','rationale':'attention'}})['result']['structuredContent']['decision_id']
    try:
        kernel.record_decision(decision,nodes[0]); raise AssertionError('self-authorisation allowed')
    except PermissionError: pass
    rpc(nodes[4],'tools/call',{'name':'decision_challenge','arguments':{'decision_id':decision,'challenge':'delay risk'}})
    assert 'delay risk' in kernel.export_mission(mission)['decision'][0]['dissent']
    print('PASS authority model: five mixed human-agent/manual nodes, attribution, scopes, expiry, size cap, dissent')
finally:
    proc.kill()
