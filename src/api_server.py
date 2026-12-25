from http.server import BaseHTTPRequestHandler,HTTPServer
import json
from src import kernel
class H(BaseHTTPRequestHandler):
    def actor(self):
        h=self.headers.get('Authorization',''); return kernel.authenticate(h[7:] if h.startswith('Bearer ') else '')
    def send_json(self,obj,code=200):
        b=json.dumps(obj).encode(); self.send_response(code); self.send_header('Content-Type','application/json'); self.send_header('Content-Length',str(len(b))); self.end_headers(); self.wfile.write(b)
    def do_GET(self):
        if self.path.startswith('/missions/') and self.path.endswith('/export'):
            mid=self.path.split('/')[2]; self.actor(); return self.send_json(kernel.export_mission(mid))
        self.send_json({'error':'not_found'},404)
    def do_POST(self):
        data=json.loads(self.rfile.read(int(self.headers.get('Content-Length',0))) or b'{}')
        try:
            routes={
             '/participants':lambda: (lambda pid:{'id':pid,'token':kernel.issue_token(pid)})(kernel.add_participant(data['name'],data['role'])),
             '/missions':lambda: {'id':kernel.create_mission(data['beneficiary'],data['problem'],data['outcome'],data['stop_conditions'],data['success_criteria'])},
             '/consents':lambda: {'id':kernel.grant_consent(data['participant_id'],data['mission_id'],data.get('scope','mission'),data.get('external_allowed',False))},
             '/tasks':lambda: {'id':kernel.create_task(data['mission_id'],data['owner_id'],data['title'],data['expected_output'])},
             '/contributions':lambda: {'id':kernel.record_contribution(data['mission_id'],data['author_id'],data['function'],data['summary'],data['consequence'])},
             '/decisions/propose':lambda: {'id':kernel.propose_decision(data['mission_id'],data['author_id'],data['decision'],data['rationale'],data.get('dissent',''))},
             '/evidence':lambda: {'id':kernel.record_evidence(data['mission_id'],data['author_id'],data['claim'],data.get('source_ref'),data.get('status','unchecked'))},
             '/resources':lambda: {'id':kernel.record_resource(data['mission_id'],data['participant_id'],data.get('human_minutes',0),data.get('muse_minutes',0),data.get('coordination_minutes',0),data.get('activity_class','productive'))},
            }
            if self.path not in routes: return self.send_json({'error':'not_found'},404)
            actor='bootstrap' if self.path=='/participants' else self.actor()
            # actor overrides author/owner fields where present to prevent impersonation
            for f in ['author_id','owner_id','participant_id']:
                if f in data and actor!='bootstrap': data[f]=actor
            key=self.headers.get('Idempotency-Key')
            out=kernel.idempotent(actor,self.path,key,data,routes[self.path])
            self.send_json(out,201)
        except Exception as e: self.send_json({'error':str(e)},400)
if __name__=='__main__':
    import os,sys
    if os.environ.get('ALLOW_UNSAFE_REST')!='1': sys.exit('REST server disabled: unsafe for deployment; use MCP endpoint + admin script')
    HTTPServer(('127.0.0.1',8765),H).serve_forever()
