import os,tempfile
os.environ['MUSE_NETWORK_DB']=tempfile.mktemp(suffix='.db')
from src import kernel
nodes=[kernel.add_participant(f'Node {i}','node') for i in range(1,6)]
m=kernel.create_mission('Internal rehearsal','Coordinate decision without founder','Reconstructable decision','Stop if dissent lost','Survive coordinator absence')
for n in nodes: kernel.grant_consent(n,m,scope='read write authorise')
coord,evidence,alt,verifier,backup=nodes
t=kernel.create_task(m,coord,'Coordinate evidence review','Decision brief')
th=kernel.create_thread(m,coord,'Evidence dispute',t)
kernel.send_message(m,th,evidence,'muse',evidence,'evidence','Finding A supported','digest')
kernel.send_message(m,th,alt,'muse',alt,'challenge','Finding B contradicts A','interrupt')
kernel.record_evidence(m,evidence,'A true','source A','supported')
kernel.record_evidence(m,alt,'B true','source B','contradicted')
d=kernel.propose_decision(m,coord,'Proceed with A','Coordinator summary','')
kernel.challenge_decision(d,alt,'B not considered; do not present as unanimous')
# coordinator disappears; handoff to backup, explicit ack required
h=kernel.handoff_task(t,coord,backup,'coordinator unavailable','Evidence disputed; decision proposed not authorised','Resolve A vs B')
assert kernel.mission_state(m,backup)['pending_handoffs']
kernel.acknowledge_handoff(h,backup,'accepted')
# revoke one Muse/node consent; action must stop
kernel.revoke_consent(evidence,m)
try:
    kernel.send_message(m,th,evidence,'muse',evidence,'evidence','late','digest'); raise AssertionError('revoked acted')
except PermissionError: pass
# overload: many digest messages, state still legible
for i in range(20): kernel.send_message(m,th,verifier,'muse',verifier,'signal',f'noise {i}','silent')
state=kernel.mission_state(m,backup)
assert state['disputed'] and 'CHALLENGE' in state['disputed'][0]['dissent']
assert state['tasks'][0]['owner_id']==backup
# proposer cannot authorise own decision; backup authorises revised? record with dissent preserved
try:
    kernel.record_decision(d,coord); raise AssertionError('self-authorised')
except PermissionError: pass
kernel.record_decision(d,backup)
state=kernel.mission_state(m,backup)
print('PASS Missing Coordinator rehearsal')
print('goal:',state['goal']); print('owner:',state['tasks'][0]['owner_id']==backup); print('dissent preserved:',bool(state['disputed'])); print('decision:',state['decisions'][0]['status'])
