#!/usr/bin/env python3
"""Builds the paper's web pages from the day files in editions/.

  python make/build.py OUT                   newest 7 editions, with photos (what GitHub runs)
  python make/build.py OUT --only 2026-12-30 --no-photos      one edition, for a look before publishing
  python make/build.py --check               only checks the day files
"""
import argparse, datetime as dt, glob, html, io, json, os, re, sys, urllib.parse, urllib.request
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE); ROOT=os.path.dirname(HERE)
import styles; from art import ART; import book
BASE=os.environ.get("BASE_URL","https://joshgapat.github.io/daily-paper").rstrip("/")
KEEP=7
TAGS=re.compile(r"</?(em|strong|a|br)(\s+href=\"https://[^\"]+\")?\s*/?>")
def plain(t): return html.unescape(re.sub(r"<[^>]+>","",t))
def stories(e): return [s for sec in e["sections"] for s in sec["stories"]]
def texts(e):
    for s in stories(e): yield s["headline"]; yield from s["body"]; yield s.get("solid","")
    for l in e["lessons"]:
        yield l["headline"]
        for b in l["body"]: yield from ([b] if isinstance(b,str) else b.get("list") or b.get("steps") or [b.get("box","")])
def words(e): return sum(len(plain(t).split()) for t in texts(e))
def minutes(e): return max(5,round(words(e)/230))
def load():
    out={}
    for f in sorted(glob.glob(os.path.join(ROOT,"editions","*.json"))): out[os.path.basename(f)[:-5]]=json.load(open(f,encoding="utf-8"))
    return out
def check(key,e,others):
    bad=[]; say=bad.append
    try: dt.date.fromisoformat(key)
    except ValueError: say("the file name must be a date like 2026-12-30.json")
    if e.get("date")!=key: say("'date' must match the file name")
    if e.get("style") and e["style"] not in styles.STYLES: say(f"unknown style {e['style']!r}")
    f=e["front"]
    if len(f["headline"])>62: say("front headline is over 62 characters")
    if len(plain(f["deck"]))>135: say("front deck is over 135 characters")
    if len(f["teasers"])!=4: say("the front page needs exactly 4 teasers")
    n=len(stories(e))
    for w,x in [("front",f)]+[("teaser",t) for t in f["teasers"]]:
        if not 1<=x.get("story",0)<=n: say(f"{w} needs 'story', the number of the story it opens (1 to {n})")
    if len(f["callouts"])!=3: say("the front page needs exactly 3 callouts")
    if len(f["bubble"].split("|"))>3 or max(map(len,f["bubble"].split("|")))>18: say("bubble: at most 3 lines of 18 characters, split with |")
    if any(len(l)>14 for c in f["callouts"] for l in c.split("|")): say("callouts: at most 14 characters a line, split with |")
    if len(f["figure"])>38: say("figure caption is over 38 characters")
    for t in f["teasers"]:
        if len(t["headline"])>58: say(f"teaser is over 58 characters: {t['headline']}")
        if len(t["label"])>11: say(f"teaser label is over 11 characters: {t['label']}")
    for a in [f["art"]]+[t["art"] for t in f["teasers"]]+[s["art"] for s in e["sections"]+e["lessons"]]:
        if a not in ART: say(f"no picture called {a!r}")
    for s in e["sections"]+e["lessons"]:
        if len(s["title"])>14: say(f"section title is over 14 characters: {s['title']}")
    urls=[s["source"]["url"] for s in stories(e)]
    old={s["source"]["url"]:k for k,o in others.items() if k!=key and k<key for s in stories(o)}
    for u in urls:
        if not u.startswith("https://"): say(f"story link must start with https:// ({u})")
        if u in old: say(f"story already ran on {old[u]}: {u}")
    if len(set(urls))!=len(urls): say("two stories share a link")
    for t in list(texts(e))+[f["headline"],f["deck"]]+[t["headline"] for t in f["teasers"]]:
        if "\u2014" in t: say(f"long dash in: {t[:60]}")
        if re.search(r"[<>]",TAGS.sub("",t)): say(f"only em, strong, a and br tags are allowed: {t[:60]}")
    if not 1200<=words(e)<=3900: say(f"{words(e)} words; aim for 2,000 to 3,500")
    if not 2<=len(e.get("full_reads",[]))<=5: say("give 2 to 5 full_reads")
    return bad

UA={"User-Agent":"daily-paper/1.0 (https://github.com/joshGAPAT/daily-paper)"}
def photo(p,path):
    """one openly licensed picture from Wikimedia Commons, saved as a JPEG; returns its credit line, or None"""
    from PIL import Image
    q=urllib.parse.urlencode(dict(action="query",titles="File:"+p["commons"],prop="imageinfo",iiprop="url|extmetadata|mime",iiurlwidth=1280,format="json"))
    try:
        r=json.load(urllib.request.urlopen(urllib.request.Request("https://commons.wikimedia.org/w/api.php?"+q,headers=UA),timeout=30))
        ii=next(iter(r["query"]["pages"].values()))["imageinfo"][0]; m=ii["extmetadata"]; lic=m.get("LicenseShortName",{}).get("value","")
        if not re.match(r"(CC0|Public domain|PD|CC BY(-SA)? \d)",lic,re.I): print(f"  photo skipped, license is {lic!r}: {p['commons']}"); return None
        raw=urllib.request.urlopen(urllib.request.Request(ii.get("thumburl") or ii["url"],headers=UA),timeout=60).read()
        im=Image.open(io.BytesIO(raw)).convert("RGBA"); bg=Image.new("RGBA",im.size,"white"); bg.alpha_composite(im); im=bg.convert("RGB"); im.thumbnail((1072,1000)); im.save(path,"JPEG",quality=86)
        who=" ".join(plain(m.get("Artist",{}).get("value","")).split())[:90] or "unknown author"; url=m.get("LicenseUrl",{}).get("value","")
        l=f'<a href="{html.escape(url)}">{html.escape(lic)}</a>' if url.startswith("http") else html.escape(lic)
        return f'Photo: {html.escape(who)}, {l}, <a href="{html.escape(ii["descriptionurl"])}">Wikimedia Commons</a>, resized'
    except Exception as x: print(f"  photo skipped ({type(x).__name__}: {x}): {p['commons']}"); return None

def origin(s):
    """'Read more at X' and 'The study in X' become plain X"""
    return re.sub(r"^(Read more at|Patch notes at|Deal tracker at)\s+(the\s+)?","",s["source"]["name"])
def build(key,e,out,studio,photos=True):
    d=dt.date.fromisoformat(key); rev=e.get("rev",1); style=e.get("style") or styles.for_day(d)
    n=d.day; suf="th" if 10<=n%100<=20 else {1:"st",2:"nd",3:"rd"}.get(n%10,"th"); long=f"{d:%A}, {d:%B} {n}"; f=e["front"]; mins=minutes(e)
    esc=lambda t:t
    c=dict(day=f"{d:%A}",date=f"{d:%B} {n}, {d.year}",date_long=f"The {n}{suf} of {d:%B}, {d.year}",mins=mins,head=f["headline"],deck=f["deck"],art=f["art"],bubble=f["bubble"],figure=f["figure"],callouts=f["callouts"],t=f["teasers"])
    img=os.path.join(out,"img"); os.makedirs(img,exist_ok=True); squeezed=[]
    name=lambda x:f"{key}-r{rev}-{x}.jpg"; src=lambda x:f"{BASE}/img/{name(x)}"
    squeezed+=studio.shoot(styles.front(style,c),os.path.join(img,name("front")),styles.H); front,boxes=studio.png,studio.boxes; banners={}; pics={}
    b=[f'<p><img src="{src("front")}" width="1072" height="1448" alt="{html.escape(f"{long}. {f["headline"]}",quote=True)}"></p>',f'<p><a href="{BASE}/">Get the version with a front page you can tap</a></p>']
    def ban(s,i):
        x=f"s{i}"; squeezed.extend(studio.shoot(styles.banner(style,s["title"],s["art"]),os.path.join(img,name(x)),230)); b.append(f'<p><img src="{src(x)}" width="1072" height="230" alt="{html.escape(s["title"])}"></p>'); banners[s["title"]]=open(os.path.join(img,name(x)),"rb").read()
    k=0; i=0
    for sec in e["sections"]:
        i+=1; ban(sec,i)
        for s in sec["stories"]:
            k+=1; b.append(f'<h2>{k}. {s["headline"]}</h2>'); p=s.get("photo")
            if p and photos:
                cr=photo(p,os.path.join(img,name(f"p{k}")))
                if cr: pics[k]=(open(os.path.join(img,name(f"p{k}")),"rb").read(),cr); b.append(f'<p><img src="{src(f"p{k}")}" alt="{html.escape(p["alt"],quote=True)}"></p><p><em>{html.escape(p["alt"])} {cr}</em></p>')
            b+= [f"<p>{t}</p>" for t in s["body"]]
            if s.get("solid"): b.append(f'<p><em>How solid is this?</em> {s["solid"]}</p>')
            b.append(f'<p><em>From {html.escape(origin(s))}</em></p>')
    b.append(f"<p>Which ones did you like? Tell Claude the numbers and tomorrow’s paper will lean that way.</p>")
    for l in e["lessons"]:
        i+=1; ban(l,i); b.append(f'<h2>{l["headline"]}</h2>')
        for t in l["body"]:
            if isinstance(t,str): b.append(f"<p>{t}</p>")
            elif "list" in t: b.append("<ul>"+"".join(f"<li>{x}</li>" for x in t["list"])+"</ul>")
            elif "steps" in t: b.append("<ol>"+"".join(f"<li>{x}</li>" for x in t["steps"])+"</ol>")
            elif "box" in t: b.append(f'<blockquote><p>{t["box"]}</p></blockquote>')
    b.append("<h2>Where these stories came from</h2><ol>"+"".join(f'<li><a href="{html.escape(s["source"]["url"],quote=True)}">{html.escape(origin(s))}</a></li>' for s in stories(e))+"</ol>")
    book.make(os.path.join(out,f"{key}.kepub.epub"),key,rev,c["day"],c["date"],style,e,io.BytesIO(front),boxes,banners,pics,origin)
    page=f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><title>{long}</title><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex"><meta name="edition" content="{key}-r{rev}"><meta property="og:title" content="{long}"><meta property="og:image" content="{src("front")}"><meta name="description" content="{html.escape(plain(f["deck"]),quote=True)}">
<style>body{{max-width:38rem;margin:0 auto;padding:1rem;font:1.15rem/1.6 Georgia,serif;color:#111;background:#fff}}img{{max-width:100%;height:auto;display:block}}h1,h2{{line-height:1.2}}</style></head>
<body><article><h1>{long}</h1>
{chr(10).join(b)}
</article></body></html>'''
    open(os.path.join(out,f"{key}.html"),"w",encoding="utf-8").write(page)
    print(f"{key}: {styles.LABEL[style]}, {k} stories, {words(e)} words, {mins} min"+(f"; text too tight in: {squeezed}" if squeezed else ""))
    return long
def main():
    a=argparse.ArgumentParser(); a.add_argument("out",nargs="?"); a.add_argument("--only"); a.add_argument("--check",action="store_true"); a.add_argument("--no-photos",action="store_true"); a=a.parse_args()
    ed=load(); keys=[a.only] if a.only else sorted(ed)[-KEEP:]; wrong=0
    for k in keys:
        for m in check(k,ed[k],ed): print(f"{k}: {m}"); wrong+=1
    if wrong: sys.exit(f"{wrong} thing(s) to fix")
    if a.check or not a.out: print("day files look right"); return
    from render import Studio
    os.makedirs(a.out,exist_ok=True)
    with Studio() as s: names={k:build(k,ed[k],a.out,s,not a.no_photos) for k in keys}
    last=keys[-1]; pic=lambda k:f'img/{k}-r{ed[k].get("rev",1)}-front.jpg'
    open(os.path.join(a.out,"index.html"),"w",encoding="utf-8").write('<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>Daily paper</title><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex"><style>body{margin:0 auto;padding:12px;max-width:640px;font:22px/1.4 Georgia,serif;color:#111;background:#fff;text-align:center}img{width:100%;height:auto;border:0;display:block}a{color:#111}.get{display:block;border:4px solid #111;padding:16px;margin:0 0 14px;font-size:28px;font-weight:bold;text-decoration:none}.old a{display:block;padding:14px;border-top:1px solid #888;text-decoration:none}</style></head><body>'
      +f'<a class="get" href="{last}.kepub.epub">Download {names[last]}</a><a href="{last}.kepub.epub"><img src="{pic(last)}" alt="Front page for {names[last]}"></a><div class="old">'+"".join(f'<a href="{k}.kepub.epub">{names[k]}</a>' for k in reversed(keys[:-1]))+"</div></body></html>")
if __name__=="__main__": main()
