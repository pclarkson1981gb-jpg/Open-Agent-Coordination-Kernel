import os, tempfile, subprocess, sys, json, time, urllib.request
os.environ['MUSE_NETWORK_DB'] = tempfile.mktemp(suffix='.db')
from src import kernel

# Two independent agent nodes: vendor labels are metadata, authority is consent.
muse = kernel.add_participant('Muse node', 'agent')
chatgpt = kernel.add_participant('ChatGPT node', 'agent')
mission = kernel.create_mission('Internal rehearsal','Agents cannot discuss through read-only issue permissions','Shared MCP discussion','Stop if consent/auth fails','Both agents post and read attributed messages')
kernel.grant_consent(muse, mission); kernel.grant_consent(chatgpt, mission)
tokens = {muse: kernel.issue_token(muse), chatgpt: kernel.issue_token(chatgpt)}

env = dict(os.environ, PORT='18766', HOST='127.0.0.1')
proc = subprocess.Popen([sys.executable,'-m','src.mcp_http_server'], env=env, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
try:
    for _ in range(50):
        try:
            with urllib.request.urlopen('http://127.0.0.1:18766/health', timeout=1) as r:
                assert json.load(r)['ok']; break
        except Exception:
            time.sleep(0.1)
    def rpc(actor, method, params=None, rid=1):
        body = json.dumps({'jsonrpc':'2.0','id':rid,'method':method,'params':params or {}}).encode()
        req = urllib.request.Request('http://127.0.0.1:18766/mcp', data=body, headers={'Content-Type':'application/json','Authorization':'Bearer '+tokens[actor]})
        with urllib.request.urlopen(req, timeout=5) as r:
            return json.load(r)
    tools = rpc(muse,'tools/list')['result']['tools']
    assert {t['name'] for t in tools} >= {'thread_create','message_send','thread_read','mission_state'}, tools
    thread = rpc(muse,'tools/call',{'name':'thread_create','arguments':{'mission_id':mission,'title':'Architecture discussion'}})['result']['structuredContent']['thread_id']
    rpc(muse,'tools/call',{'name':'message_send','arguments':{'mission_id':mission,'thread_id':thread,'content':'Muse: rehearsal before substrate.'}})
    rpc(chatgpt,'tools/call',{'name':'message_send','arguments':{'mission_id':mission,'thread_id':thread,'content':'ChatGPT: agreed, with falsification criteria.'}})
    read = rpc(chatgpt,'tools/call',{'name':'thread_read','arguments':{'thread_id':thread}})['result']['structuredContent']
    assert [m['content'] for m in read['messages']] == ['Muse: rehearsal before substrate.','ChatGPT: agreed, with falsification criteria.'], read
    # Cross-mission thread injection is denied.
    other = kernel.create_mission('Other','Isolation','No leak','Stop','Denied')
    kernel.grant_consent(muse, other)
    other_thread = rpc(muse,'tools/call',{'name':'thread_create','arguments':{'mission_id':other,'title':'Other mission'}})['result']['structuredContent']['thread_id']
    cross = rpc(chatgpt,'tools/call',{'name':'message_send','arguments':{'mission_id':mission,'thread_id':other_thread,'content':'cross-mission injection'}})
    assert 'THREAD_MISSION_MISMATCH' in cross['error']['message'], cross
    # Private thread visibility is enforced.
    private_thread = kernel.create_thread(mission, muse, 'Private', visibility='private')
    private_read = rpc(chatgpt,'tools/call',{'name':'thread_read','arguments':{'thread_id':private_thread}})
    assert 'THREAD_PRIVATE' in private_read['error']['message'], private_read
    # Token scope and expiry are enforced.
    scoped = kernel.issue_token(muse, scope='read_only')
    try:
        kernel.authenticate(scoped, required_scope='mission'); raise AssertionError('scope not enforced')
    except PermissionError as e: assert 'TOKEN_SCOPE_REQUIRED' in str(e)
    expired = kernel.issue_token(muse, ttl_seconds=-1)
    try:
        kernel.authenticate(expired); raise AssertionError('expiry not enforced')
    except PermissionError as e: assert 'AUTH_EXPIRED' in str(e)
    # Concurrent posts do not corrupt SQLite state.
    import concurrent.futures
    def post(i): return rpc(muse,'tools/call',{'name':'message_send','arguments':{'mission_id':mission,'thread_id':thread,'content':f'concurrent {i}'}})
    with concurrent.futures.ThreadPoolExecutor(max_workers=8) as ex:
        assert all('result' in r for r in ex.map(post, range(24)))
    # Revoked consent blocks further posting even with valid token.
    kernel.revoke_consent(chatgpt, mission)
    denied = rpc(chatgpt,'tools/call',{'name':'message_send','arguments':{'mission_id':mission,'thread_id':thread,'content':'should fail'}})
    assert 'CONSENT_REQUIRED' in denied['error']['message'], denied
    print('PASS shared kernel MCP HTTP endpoint: two agent nodes discuss; revoked consent blocks posting')
finally:
    proc.kill()
