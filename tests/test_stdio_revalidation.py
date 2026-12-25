import os,tempfile,subprocess,sys,json
os.environ['MUSE_NETWORK_DB']=tempfile.mktemp(suffix='.db')
from src import kernel
m=kernel.create_mission('internal','p','o','s','c')
a=kernel.add_participant('A','node',principal_id='human:a',agent_id='agent:a'); kernel.grant_consent(a,m)
tok=kernel.issue_token(a)
proc=subprocess.Popen([sys.executable,'-m','src.mcp_server'],stdin=subprocess.PIPE,stdout=subprocess.PIPE,text=True,env=dict(os.environ,OACK_TOKEN=tok))
def call():
 proc.stdin.write(json.dumps({'jsonrpc':'2.0','id':1,'method':'tools/call','params':{'name':'contribution_record','arguments':{'mission_id':m,'author_id':'spoof','function':'evidence','summary':'x','consequence':'y'}}})+'\n'); proc.stdin.flush(); return json.loads(proc.stdout.readline())
assert 'result' in call()
kernel.revoke_token(tok); resp=call(); assert 'error' in resp,resp
proc.kill(); print('PASS stdio revalidation after token revocation')
