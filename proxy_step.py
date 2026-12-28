import os, json, subprocess, urllib.parse, urllib.request, tarfile, io
url=os.environ['UK_PROXY']; u=urllib.parse.urlparse(url)
cfg={"log":{"level":"warn"},"inbounds":[{"type":"mixed","tag":"in","listen":"127.0.0.1","listen_port":1080}],"outbounds":[{"type":"socks","tag":"out","server":u.hostname,"server_port":u.port,"version":"5","username":urllib.parse.unquote(u.username or ''),"password":urllib.parse.unquote(u.password or '')}],"route":{"final":"out"}}
open('sb.json','w').write(json.dumps(cfg))
data=urllib.request.urlopen('https://github.com/SagerNet/sing-box/releases/download/v1.11.15/sing-box-1.11.15-linux-amd64.tar.gz').read()
tarfile.open(fileobj=io.BytesIO(data)).extractall('.')
import glob, shutil
shutil.copy(glob.glob('sing-box-*/sing-box')[0],'sing-box'); os.chmod('sing-box',0o755)
subprocess.Popen(['./sing-box','run','-c','sb.json'],stdout=open('sb.log','w'),stderr=subprocess.STDOUT)
import time; time.sleep(3)
print(urllib.request.build_opener(urllib.request.ProxyHandler({'http':'http://127.0.0.1:1080','https':'http://127.0.0.1:1080'})).open('https://api.ip.sb/ip',timeout=15).read().decode())
