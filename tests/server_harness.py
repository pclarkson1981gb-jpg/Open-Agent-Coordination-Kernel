import os,socket,subprocess,sys,time,urllib.request
def start_server():
    sock=socket.socket(); sock.bind(('127.0.0.1',0)); port=sock.getsockname()[1]; sock.close()
    proc=subprocess.Popen([sys.executable,'-m','src.mcp_http_server'],env=dict(os.environ,PORT=str(port),HOST='127.0.0.1'),stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True)
    base=f'http://127.0.0.1:{port}'
    for _ in range(50):
        if proc.poll() is not None:
            raise RuntimeError('server exited during startup: '+proc.stdout.read())
        try:
            urllib.request.urlopen(base+'/health',timeout=1); return proc,base
        except Exception: time.sleep(.1)
    proc.kill(); raise RuntimeError('server did not become ready')
