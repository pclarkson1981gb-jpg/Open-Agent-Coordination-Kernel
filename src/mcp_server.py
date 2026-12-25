import sys,json
from src import kernel
TOOLS={
 'mission_export':lambda a:kernel.export_mission(a['mission_id']),
 'task_create':lambda a:{'id':kernel.create_task(a['mission_id'],a['owner_id'],a['title'],a['expected_output'])},
 'contribution_record':lambda a:{'id':kernel.record_contribution(a['mission_id'],a['author_id'],a['function'],a['summary'],a['consequence'])},
 'decision_propose':lambda a:{'id':kernel.propose_decision(a['mission_id'],a['author_id'],a['decision'],a['rationale'],a.get('dissent',''))},
 'evidence_record':lambda a:{'id':kernel.record_evidence(a['mission_id'],a['author_id'],a['claim'],a.get('source_ref'),a.get('status','unchecked'))},
 'resource_record':lambda a:{'id':kernel.record_resource(a['mission_id'],a['participant_id'],a.get('human_minutes',0),a.get('muse_minutes',0),a.get('coordination_minutes',0),a.get('activity_class','productive'))},
}
for line in sys.stdin:
    req=json.loads(line); method=req.get('method'); rid=req.get('id')
    try:
        if method=='initialize': result={'protocolVersion':'2024-11-05','capabilities':{'tools':{}},'serverInfo':{'name':'muse-network-kernel','version':'0.1'}}
        elif method=='tools/list': result={'tools':[{'name':k,'description':k,'inputSchema':{'type':'object'}} for k in TOOLS]}
        elif method=='tools/call':
            p=req['params']; out=TOOLS[p['name']](p.get('arguments',{})); result={'content':[{'type':'text','text':json.dumps(out)}]}
        else: raise ValueError('unknown_method')
        print(json.dumps({'jsonrpc':'2.0','id':rid,'result':result}),flush=True)
    except Exception as e: print(json.dumps({'jsonrpc':'2.0','id':rid,'error':{'code':-32000,'message':str(e)}}),flush=True)
