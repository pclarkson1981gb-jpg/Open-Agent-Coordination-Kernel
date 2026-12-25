import os,tempfile,subprocess,sys,json,time,urllib.request,urllib.error
os.environ['MUSE_NETWORK_DB']=tempfile.mktemp(suffix='.db')
from src import kernel
mission=kernel.create_mission('Internal','E2E authority','Reconstructable transition','Stop on bypass','HTTP authority boundary holds')
a=kernel.add_participant('Human A','node',principal_id='human:a',agent_id='muse:a')
b_agent=kernel.add_participant('Human B agent node','node',principal_id='human:b',agent_id='chatgpt:b')
b_manual=kernel.add_participant('Human B manual','node',principal_id='human:b',agent_id=None,kind='manual')
for pid in [a,b_agent,b_manual]: kernel.grant_consent(pid,mission,scope='read write authorise')
muse_token=kernel.issue_token(a)
proc=subprocess.Popen([sys.executable,'-m','src.mcp_http_server'],env=dict(os.environ,PORT='18769',HOST='127.0.0.1'),stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True)
try:
    for _ in range(50):
        try: urllib.request.urlopen('http://127.0.0.1:18769/health',timeout=1); break
        except Exception: time.sleep(.1)
    def rpc(token,name,args):
        body=json.dumps({'jsonrpc':'2.0','id':1,'method':'tools/call','params':{'name':name,'arguments':args}}).encode()
        req=urllib.request.Request('http://127.0.0.1:18769/mcp',data=body,headers={'Content-Type':'application/json','Authorization':'Bearer '+token})
        try:
            with urllib.request.urlopen(req,timeout=5) as r: return r.status,json.load(r)
        except urllib.error.HTTPError as e: return e.code,json.load(e)
    thread=rpc(muse_token,'thread_create',{'mission_id':mission,'title':'E2E'})[1]['result']['structuredContent']['thread_id']
    rpc(muse_token,'message_send',{'mission_id':mission,'thread_id':thread,'content':'Muse contribution'})
    decision=rpc(muse_token,'decision_propose',{'mission_id':mission,'decision':'Proceed','rationale':'Muse recommendation'})[1]['result']['structuredContent']['decision_id']
    kernel.replace_agent(a,'claude:a')
    code,body=rpc(muse_token,'message_send',{'mission_id':mission,'thread_id':thread,'content':'old Muse'})
    assert code==401,body
    claude_token=kernel.issue_token(a,scope='mission:read mission:write mission:authorise')
    assert 'result' in rpc(claude_token,'message_send',{'mission_id':mission,'thread_id':thread,'content':'Claude contribution'})[1]
    denied=rpc(claude_token,'decision_authorise',{'decision_id':decision})[1]
    assert 'HUMAN_AUTHORISER_REQUIRED' in denied['error']['message'],denied
    # Human B cannot authorise own principal's proposal via manual node.
    b_decision=rpc(kernel.issue_token(b_agent),'decision_propose',{'mission_id':mission,'decision':'B proposal','rationale':'agent'})[1]['result']['structuredContent']['decision_id']
    b_token=kernel.issue_token(b_manual,scope='mission:read mission:write mission:authorise')
    denied=rpc(b_token,'decision_authorise',{'decision_id':b_decision})[1]
    assert 'PROPOSER_CANNOT_AUTHORISE_OWN_DECISION' in denied['error']['message'],denied
    # Distinct manual human authorises A's proposal once only.
    assert 'result' in rpc(b_token,'decision_authorise',{'decision_id':decision})[1]
    denied=rpc(b_token,'decision_authorise',{'decision_id':decision})[1]
    assert 'DECISION_NOT_PROPOSED' in denied['error']['message'],denied
    msgs=kernel.read_thread(thread,b_manual)['messages']
    assert [m['agent_id'] for m in msgs]==['muse:a','claude:a'],msgs
    history=[dict(r) for r in kernel.conn.execute('select agent_id,status from agent_attachment where participant_id=? order by started_at',(a,))]
    assert history==[{'agent_id':'muse:a','status':'revoked'},{'agent_id':'claude:a','status':'active'}],history
    print('PASS E2E HTTP authority transition: attachment history, credential death, agent denial, distinct human authorisation, state guard')
finally: proc.kill()
