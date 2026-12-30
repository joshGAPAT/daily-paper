"""Turns the drawn pages into pictures with Chrome."""
import base64, glob, os, shutil
from playwright.sync_api import sync_playwright
import styles
HERE=os.path.dirname(os.path.abspath(__file__)); FONTS=os.path.join(HERE,"..","fonts")
FF=[("Press Start 2P","press-start-2p-latin-400",400),("Jersey 10","jersey-10-latin-400",400),("UnifrakturCook","unifrakturcook-latin-700",700),("IM Fell English","im-fell-english-latin-400",400),("Shrikhand","shrikhand-latin-400",400),("Caprasimo","caprasimo-latin-400",400),("Bangers","bangers-latin-400",400),("Comic Neue","comic-neue-latin-700",700),("Old Standard TT","old-standard-tt-latin-400",400),("Old Standard TT","old-standard-tt-latin-700",700),("Chakra Petch","chakra-petch-latin-500",500),("Chakra Petch","chakra-petch-latin-600",600),("Chakra Petch","chakra-petch-latin-700",700),("DM Sans","dm-sans-latin-500",500),("DM Sans","dm-sans-latin-700",700),("Special Elite","special-elite-latin-400",400),("Modak","modak-latin-400",400),("Cinzel Decorative","cinzel-decorative-latin-700",700),("Cinzel Decorative","cinzel-decorative-latin-900",900),("VT323","vt323-latin-400",400),("Silkscreen","silkscreen-latin-400",400),("Silkscreen","silkscreen-latin-700",700),("Permanent Marker","permanent-marker-latin-400",400),("Rubik Mono One","rubik-mono-one-latin-400",400),("Abril Fatface","abril-fatface-latin-400",400),("Bowlby One","bowlby-one-latin-400",400)]
def _css():
    b=lambda f:base64.b64encode(open(os.path.join(FONTS,f+".woff2"),"rb").read()).decode(); o=""
    for fam,f,w in FF: o+=f"@font-face{{font-family:'{fam}';font-weight:{w};src:url(data:font/woff2;base64,{b(f+'-normal')})}}"
    for fam,f in (("IM Fell English","im-fell-english-latin-400-italic"),("Old Standard TT","old-standard-tt-latin-400-italic")): o+=f"@font-face{{font-family:'{fam}';font-style:italic;src:url(data:font/woff2;base64,{b(f)})}}"
    return o
FIT="""async()=>{await document.fonts.ready;await Promise.all([...document.fonts].map(f=>f.load().catch(()=>0)));const bad=[];
document.querySelectorAll('[data-fit]').forEach(e=>{const [hi,lo]=e.dataset.fit.split(' ').map(Number);const ok=()=>e.scrollHeight<=e.clientHeight+1&&e.scrollWidth<=e.clientWidth+1;let a=lo,b=hi;e.style.fontSize=hi+'px';
if(!ok()){while(b-a>.5){const m=(a+b)/2;e.style.fontSize=m+'px';ok()?a=m:b=m}e.style.fontSize=a+'px'}if(!ok())bad.push(e.textContent.trim().slice(0,50))});return bad}"""
BOXES="""()=>{const h=[...document.querySelectorAll('h2')];return h.map(x=>{let e=x;while(e.parentElement&&e.parentElement!==document.body&&e.parentElement.querySelectorAll('h2').length===1)e=e.parentElement;const r=e.getBoundingClientRect();return{x:r.x,y:r.y,w:r.width,h:r.height}})}"""
class Studio:
    def __enter__(s):
        s.pw=sync_playwright().start(); exe=next((p for p in("/usr/bin/google-chrome","/usr/bin/chromium") if os.path.exists(p)),None)
        s.b=s.pw.chromium.launch(executable_path=exe,args=["--no-sandbox"]) if exe else s.pw.chromium.launch()
        s.css=_css(); s.page=s.b.new_page(viewport={"width":1072,"height":1448}); s.small=s.b.new_page(); s.cache={}; s.boxes=[]; styles.PIX=s.pix; return s
    def __exit__(s,*a): s.b.close(); s.pw.stop()
    def pix(s,body,cols,rows):
        k=(body,cols,rows)
        if k not in s.cache:
            s.small.set_viewport_size({"width":cols,"height":rows})
            s.small.set_content(f'<body style="margin:0;background:transparent"><svg width="{cols}" height="{rows}" viewBox="{styles.VB}" shape-rendering="crispEdges" style="display:block">{body}</svg>')
            s.cache[k]="data:image/png;base64,"+base64.b64encode(s.small.screenshot(omit_background=True)).decode()
        return s.cache[k]
    def shoot(s,html,path,h,quality=88):
        s.page.set_viewport_size({"width":1072,"height":h}); s.page.set_content(f"<!doctype html><meta charset=utf-8><style>{s.css}body{{margin:0}}</style>{html}")
        bad=s.page.evaluate(FIT); s.page.wait_for_timeout(60); os.makedirs(os.path.dirname(path) or ".",exist_ok=True)
        s.page.screenshot(path=path,type="jpeg",quality=quality) if path.endswith("jpg") else s.page.screenshot(path=path)
        s.boxes=s.page.evaluate(BOXES) if h>1000 else s.boxes
        if h>1000: s.png=s.page.screenshot()
        return bad
