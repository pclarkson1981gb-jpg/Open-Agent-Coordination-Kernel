import os, tempfile
os.environ['MUSE_NETWORK_DB']=tempfile.mktemp(suffix='.db')
from src import kernel
import subprocess, json, sys
p=kernel.add_participant('Node A','node'); q=kernel.add_participant('Node B','node')
m=kernel.create_mission('Internal rehearsal','Test plug-in','Working API/MCP','Stop if consent fails','Export with overhead')
kernel.grant_consent(p,m); kernel.grant_consent(q,m)
t=kernel.create_task(m,p,'Map comms','Protocol note')
c=kernel.record_contribution(m,q,'challenge' if False else 'alternatives','Try async digest','Reduces interrupts')
d=kernel.propose_decision(m,p,'Use digest default','Attention protection','Concern delay')
e=kernel.record_evidence(m,q,'Digest reduces interrupts','internal rehearsal','uncertain')
kernel.record_resource(m,p,60,20,15,'coordination'); kernel.record_resource(m,q,40,10,5,'productive')
exp=kernel.export_mission(m); assert exp['coordination_overhead_ratio']==0.2, exp
kernel.revoke_consent(q,m)
try:
    kernel.record_contribution(m,q,'evidence','x','y'); raise AssertionError('revoked consent allowed')
except PermissionError: pass
# MCP stdio smoke
proc=subprocess.Popen([sys.executable,'-m','src.mcp_server'],stdin=subprocess.PIPE,stdout=subprocess.PIPE,text=True,cwd='.',env=dict(os.environ,OACK_TOKEN=kernel.issue_token(p)))
proc.stdin.write(json.dumps({'jsonrpc':'2.0','id':1,'method':'tools/list'})+'\n'); proc.stdin.flush()
resp=json.loads(proc.stdout.readline()); assert len(resp['result']['tools'])==6, resp
proc.kill()
print('PASS prototype kernel + MCP tools/list; overhead',exp['coordination_overhead_ratio'])

# auth + idempotency
tok=kernel.issue_token(p); assert kernel.authenticate(tok)==p
calls={'n':0}
def make():
    calls['n']+=1; return {'id':'x'}
assert kernel.idempotent(p,'cmd','k1',{'a':1},make)=={'id':'x'}
assert kernel.idempotent(p,'cmd','k1',{'a':1},make)=={'id':'x'} and calls['n']==1
try:
    kernel.idempotent(p,'cmd','k1',{'a':2},make); raise AssertionError('idempotency conflict allowed')
except ValueError: pass
kernel.revoke_token(tok)
try:
    kernel.authenticate(tok); raise AssertionError('revoked token allowed')
except PermissionError: pass
print('PASS auth persistence idempotency; db',os.environ['MUSE_NETWORK_DB'])
