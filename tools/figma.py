# общий помощник REST: токен читается из файла и нигде не печатается
import json,subprocess,os,time,urllib.parse
TOK=open(os.path.expanduser('~/.config/dentum/figma-write.token')).read().strip()
KEY='WMlLVMRQKqWmjZvlLfEEmG'
def get(u):
    for a in range(15):
        r=subprocess.run(['curl','--noproxy','*','-s','-m','600','-H','X-Figma-Token: '+TOK,u],capture_output=True,text=True)
        try: d=json.loads(r.stdout)
        except Exception: time.sleep(5); continue
        if d.get('status')==429 or d.get('err')=='Rate limit exceeded': time.sleep(30); continue
        return d
def render(ids, fmt='png', scale=1, out='.', names=None):
    d=get(f"https://api.figma.com/v1/images/{KEY}?format={fmt}&scale={scale}&ids="+urllib.parse.quote(','.join(ids)))
    res={}
    for i in ids:
        u=(d.get('images') or {}).get(i)
        if not u: print('NO',i,str(d)[:200]); continue
        fn=f"{out}/{(names or {}).get(i, i.replace(':','-'))}.{fmt}"
        subprocess.run(['curl','--noproxy','*','-s','-o',fn,u]); res[i]=fn
    return res
def nodes(ids, depth=None):
    q=f"https://api.figma.com/v1/files/{KEY}/nodes?ids="+urllib.parse.quote(','.join(ids))+(f"&depth={depth}" if depth else "")
    return get(q)
