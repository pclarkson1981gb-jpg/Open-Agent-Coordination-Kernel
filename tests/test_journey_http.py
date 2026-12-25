import os,tempfile,json,urllib.request,urllib.error
os.environ['MUSE_NETWORK_DB']=tempfile.mktemp(suffix='.db')
from src import kernel
from tests.server_harness import start_server
m=kernel.create_mission('internal','p','o','s','c')
a=kernel.add_participant('A','coordinator',principal_id='human:a',agent_id='agent:a')
b=kernel.add_participant('B','backup',principal_id='human:b',agent_id=None,kind='manual')
for pid in (a,b): kernel.grant_consent(pid,m,scope='read write authorise')
proc,base=start_server()
def rpc(token,name,args):
 body=json.dumps({'jsonrpc':'2.0','id':1,'method':'tools/call','params':{'name':name,'arguments':args}}).encode()
 req=urllib.request.Request(base+'/mcp',data=body,headers={'Content-Type':'application/json','Authorization':'Bearer '+token})
 with urllib.request.urlopen(req,timeout=5) as r: return json.load(r)
try:
 ta=kernel.issue_token(a); tb=kernel.issue_token(b); ro=kernel.issue_token(b,scope='mission:read')
 tid=rpc(ta,'task_create',{'mission_id':m,'title':'T','expected_output':'O'})['result']['structuredContent']['task_id']
 hid=rpc(ta,'handoff_create',{'task_id':tid,'from_owner':a,'to_owner':b,'reason':'x','state':'y'})['result']['structuredContent']['handoff_id']
 rpc(tb,'handoff_acknowledge',{'handoff_id':hid,'status':'clarification'})
 assert 'result' in rpc(tb,'handoff_acknowledge',{'handoff_id':hid,'status':'accepted'})
 assert 'result' in rpc(ro,'consent_revoke',{'mission_id':m})
 print('PASS journey HTTP: handoff clarification, read-only consent revoke')
finally: proc.kill()
