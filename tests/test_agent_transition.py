import os,tempfile
os.environ['MUSE_NETWORK_DB']=tempfile.mktemp(suffix='.db')
from src import kernel
mission=kernel.create_mission('Internal','Agent replacement','Human authority survives','Stop on credential inheritance','History preserved')
human_a=kernel.add_participant('Human A','node',principal_id='human:a',agent_id='muse:a')
human_b=kernel.add_participant('Human B manual','node',principal_id='human:b',agent_id=None,kind='manual')
kernel.grant_consent(human_a,mission,scope='read write authorise')
kernel.grant_consent(human_b,mission,scope='read write authorise')
muse_token=kernel.issue_token(human_a)
thread=kernel.create_thread(mission,human_a,'Transition')
kernel.send_message(mission,thread,human_a,'agent','human:a','signal','Muse contribution')
decision=kernel.propose_decision(mission,human_a,'Proceed','Muse recommendation')
# Replace Muse with Claude: participant/principal/consent/history persist, old token dies.
kernel.replace_agent(human_a,'claude:a')
try:
    kernel.authenticate(muse_token); raise AssertionError('old Muse token survived')
except PermissionError: pass
claude_token=kernel.issue_token(human_a); assert kernel.authenticate(claude_token)==human_a
kernel.send_message(mission,thread,human_a,'agent','human:a','signal','Claude contribution')
msgs=kernel.read_thread(thread,human_b)['messages']
assert [(m['principal_id'],m['agent_id'],m['content']) for m in msgs]==[('human:a','muse:a','Muse contribution'),('human:a','claude:a','Claude contribution')],msgs
# Agent-attached node cannot authorise consequential decision; distinct manual human can.
try:
    kernel.record_decision(decision,human_a); raise AssertionError('agent authorised')
except PermissionError as e: assert 'HUMAN_AUTHORISER_REQUIRED' in str(e)
kernel.record_decision(decision,human_b)
d=kernel.export_mission(mission)['decision'][0]
assert d['proposer_principal_id']=='human:a' and d['authoriser_principal_id']=='human:b' and d['status']=='approved',d
# Consent scope: read-only consent cannot write even with write token.
reader=kernel.add_participant('Reader','node',principal_id='human:r',agent_id='agent:r')
kernel.grant_consent(reader,mission,scope='read')
try:
    kernel.send_message(mission,thread,reader,'agent','human:r','signal','no'); raise AssertionError('consent scope ignored')
except PermissionError as e: assert 'CONSENT_SCOPE_REQUIRED' in str(e)
# No-expiry token requires explicit admin choice.
try:
    kernel.issue_token(human_b,ttl_seconds=0); raise AssertionError('no-expiry accidental')
except ValueError: pass
print('PASS agent transition: human identity/consent/history persist, old credentials die, human authoriser distinct')
