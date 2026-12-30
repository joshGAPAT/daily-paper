#!/usr/bin/env python3
"""Waits until the newest edition is really online, then saves it to Instapaper, which the Kobo downloads from."""
import base64, os, re, sys, time, urllib.error, urllib.parse, urllib.request
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from build import BASE, load
def get(u):
    try:
        with urllib.request.urlopen(urllib.request.Request(u,headers={"User-Agent":"daily-paper/1.0","Cache-Control":"no-cache"}),timeout=30) as r: return r.status,r.read()
    except urllib.error.HTTPError as x: return x.code,b""
    except OSError: return 0,b""
def save(url,title):
    tok=base64.b64encode(f"{os.environ['INSTAPAPER_EMAIL'].strip()}:{os.environ['INSTAPAPER_PASSWORD'].strip()}".encode()).decode()
    for wait in (5,20,60,0):
        try:
            r=urllib.request.urlopen(urllib.request.Request("https://www.instapaper.com/api/add",data=urllib.parse.urlencode(dict(url=url,title=title)).encode(),headers={"Authorization":"Basic "+tok}),timeout=60)
            print(f"saved ({r.status}): {title}"); return True
        except urllib.error.HTTPError as x:
            print(f"Instapaper answered {x.code} for: {title}")
            if x.code in (400,401,403): return False
        except OSError as x: print(f"Instapaper did not answer ({type(x).__name__}) for: {title}")
        time.sleep(wait)
    return False
if len(sys.argv)>2: sys.exit(0 if save(sys.argv[1],sys.argv[2]) else 1)   # one article: send.py URL TITLE
ed=load(); key=sorted(ed)[-1]; e=ed[key]; tag=f'{key}-r{e.get("rev",1)}'; url=f"{BASE}/{key}.html"+(f'?v={e["rev"]}' if e.get("rev",1)>1 else "")
for _ in range(40):
    s,b=get(url+("&" if "?" in url else "?")+f"t={int(time.time())}")
    if s==200 and tag.encode() in b: break
    time.sleep(15)
else: sys.exit("the new edition never came online, so nothing was sent")
page=b.decode(); missing=[u for u in [f"{BASE}/{key}.kepub.epub"]+re.findall(r'<img src="([^"]+)"',page) if get(u)[0]!=200]
if missing: sys.exit(f"pictures not online yet: {missing}")
title=re.search(r"<title>(.*?)</title>",page)[1]
ok=[save(r["url"],r["title"]) for r in e["full_reads"]] if e.get("rev",1)==1 else []   # a corrected paper doesn't resend them
if not save(url,title): sys.exit("the paper could not be saved to Instapaper")   # last, so it sits on top of the list
print(f"{title} is on its way, with {sum(ok)} of {len(ok)} full articles")
