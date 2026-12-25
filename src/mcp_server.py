"""Legacy stdio MCP: authenticated actor-bound only. Set OACK_TOKEN; caller IDs ignored."""
import sys,json,os
from src import kernel
TOKEN=os.environ.get('OACK_TOKEN','')
def _auth():
    row=kernel.authenticate_token(TOKEN); return row['participant_id'],set((row['scope'] or '').split())
try:
    ACTOR,SCOPES=_auth()
except Exception as e:
    print(json.dumps({'jsonrpc':'2.0','id':None,'error':{'code':-32001,'message':str(e)}}),flush=True); raise SystemExit(1)
TOOLS={
 'mission_export':('mission:read',lambda a:kernel.own_export(ACTOR,a['mission_id'])),
 'task_create':('mission:write',lambda a:{'id':kernel.create_task(a['mission_id'],ACTOR,a['title'],a['expected_output'])}),
 'contribution_record':('mission:write',lambda a:{'id':kernel.record_contribution(a['mission_id'],ACTOR,a['function'],a['summary'],a['consequence'])}),
 'decision_propose':('mission:write',lambda a:{'id':kernel.propose_decision(a['mission_id'],ACTOR,a['decision'],a['rationale'],a.get('dissent',''))}),
 'evidence_record':('mission:write',lambda a:{'id':kernel.record_evidence(a['mission_id'],ACTOR,a['claim'],a.get('source_ref'),a.get('status','unchecked'))}),
 'resource_record':('mission:write',lambda a:{'id':kernel.record_resource(a['mission_id'],ACTOR,a.get('human_minutes',0),a.get('muse_minutes',0),a.get('coordination_minutes',0),a.get('activity_class','productive'))}),
}
for line in sys.stdin:
    req=json.loads(line); method=req.get('method'); rid=req.get('id')
    try:
        if method=='initialize': result={'protocolVersion':'2024-11-05','capabilities':{'tools':{}},'serverInfo':{'name':'open-agent-coordination-kernel','version':'0.2'}}
        elif method=='tools/list': result={'tools':[{'name':k,'description':k,'inputSchema':{'type':'object'}} for k in TOOLS]}
        elif method=='tools/call':
            p=req['params']; scope,fn=TOOLS[p['name']]; ACTOR,SCOPES=_auth()
            if scope not in SCOPES: raise PermissionError('TOKEN_SCOPE_REQUIRED')
            out=fn(p.get('arguments',{})); result={'content':[{'type':'text','text':json.dumps(out)}]}
        else: raise ValueError('unknown_method')
        print(json.dumps({'jsonrpc':'2.0','id':rid,'result':result}),flush=True)
    except Exception as e: print(json.dumps({'jsonrpc':'2.0','id':rid,'error':{'code':-32000,'message':str(e)}}),flush=True)
