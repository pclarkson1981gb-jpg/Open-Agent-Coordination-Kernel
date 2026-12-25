import os,tempfile
os.environ['MUSE_NETWORK_DB']=tempfile.mktemp(suffix='.db')
from src import kernel
m=kernel.create_mission('internal','p','o','s','c')
a=kernel.add_participant('A','coordinator',principal_id='human:a',agent_id='agent:a')
b=kernel.add_participant('B','backup',principal_id='human:b',agent_id=None,kind='manual')
o=kernel.add_participant('Observer','observer',principal_id='human:o',agent_id=None,kind='manual')
for pid in (a,b,o): kernel.grant_consent(pid,m,scope='read write authorise' if pid!=o else 'read')
# consent narrowing
kernel.grant_consent(a,m,scope='read')
try: kernel.record_contribution(m,a,'evidence','x','y'); raise SystemExit('narrow failed')
except PermissionError: pass
kernel.grant_consent(a,m,scope='read write authorise')
t=kernel.create_task(m,a,'Task','out'); h=kernel.handoff_task(t,a,b,'gone','state',initiator=b)
kernel.acknowledge_handoff(h,b,'declined')
try: kernel.acknowledge_handoff(h,b,'accepted'); raise SystemExit('declined accepted')
except PermissionError: pass
h2=kernel.handoff_task(t,a,b,'gone','state',initiator=b); kernel.revoke_consent(b,m)
try: kernel.acknowledge_handoff(h2,b,'accepted'); raise SystemExit('revoked accepted')
except PermissionError: pass
kernel.grant_consent(b,m,scope='read write authorise'); kernel.acknowledge_handoff(h2,b,'accepted')
exp=kernel.export_mission(m); assert exp['participant'] and exp['consent'] and exp['handoff'] and exp['acknowledgement']
state=kernel.mission_state(m,o); assert state['next_action'] and state['authority_limits'] and state['tasks'][0]['owner_name']=='B'
print('PASS journey blockers')
# clarification then accept; own export boundary
t2=kernel.create_task(m,b,'Second','out'); h3=kernel.handoff_task(t2,b,a,'x','y')
kernel.acknowledge_handoff(h3,a,'clarification'); kernel.acknowledge_handoff(h3,a,'accepted')
own=kernel.own_export(a,m); assert 'contribution' not in own and own['own']
print('PASS clarification + own export boundary')
