"""Manual participant client: no agent required. Usage: OACK_TOKEN=... python3 -m src.manual_client URL mission_state MISSION_ID"""
import os,sys,json,urllib.request
url,tool,mid=sys.argv[1],sys.argv[2],sys.argv[3]
args={'mission_id':mid}
if tool=='message_send': args.update(thread_id=sys.argv[4],content=sys.argv[5])
body=json.dumps({'jsonrpc':'2.0','id':1,'method':'tools/call','params':{'name':tool,'arguments':args}}).encode()
req=urllib.request.Request(url,data=body,headers={'Content-Type':'application/json','Authorization':'Bearer '+os.environ['OACK_TOKEN']})
print(urllib.request.urlopen(req,timeout=10).read().decode())
