"""Operator-only setup: create mission/participants/consent/tokens, revoke agent. Never expose as participant API."""
import argparse,json
from src import kernel
p=argparse.ArgumentParser(); sub=p.add_subparsers(dest='cmd',required=True)
for name,args in [('mission',['beneficiary','problem','outcome','stop','success']),('participant',['name','role','principal_id']),('consent',['participant_id','mission_id','scope']),('token',['participant_id','scope']),('revoke-agent',['participant_id'])]:
 q=sub.add_parser(name)
 for a in args: q.add_argument(a)
 q.add_argument('--agent-id'); q.add_argument('--ttl',type=int,default=7*24*3600)
a=p.parse_args()
if a.cmd=='mission': out={'mission_id':kernel.create_mission(a.beneficiary,a.problem,a.outcome,a.stop,a.success)}
elif a.cmd=='participant': out={'participant_id':kernel.add_participant(a.name,a.role,principal_id=a.principal_id,agent_id=a.agent_id,kind='manual' if not a.agent_id else 'human_agent_pair')}
elif a.cmd=='consent': out={'consent_id':kernel.grant_consent(a.participant_id,a.mission_id,scope=a.scope)}
elif a.cmd=='token': out={'token':kernel.issue_token(a.participant_id,scope=a.scope,ttl_seconds=a.ttl)}
else: kernel.replace_agent(a.participant_id,None); out={'revoked_agent_for':a.participant_id}
print(json.dumps(out))
