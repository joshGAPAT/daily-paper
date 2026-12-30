"""The paper as a Kobo book: a front page you can tap, one page per story, and buttons back."""
import html, io, os, re, uuid, zipfile
HERE=os.path.dirname(os.path.abspath(__file__))
# style: heading font file, size, accent colour used on white paper
LOOK=dict(pixel=("jersey-10",2.15,"#14245c"),medieval=("im-fell-english",1.7,"#b3121d"),card=("caprasimo",1.5,"#c2410c"),retro=("caprasimo",1.5,"#b83a12"),zine=("special-elite",1.5,"#c8136a"),comic=("bangers",1.9,"#c81e26"),desktop=("vt323",2.1,"#1a2f8f"),journal=("old-standard-tt",1.6,"#7a3416"),psych=("shrikhand",1.45,"#5a1a8c"),blueprint=("chakra-petch",1.5,"#123f86"),arcade=("bangers",1.9,"#c0147a"),tarot=("old-standard-tt",1.6,"#8a6410"))
CSS='''@font-face{font-family:"Head";src:url(head.ttf)}
body{margin:0;line-height:1.45}
h1{font-family:"Head",serif;font-weight:normal;font-size:%(size)sem;line-height:1.08;margin:.55em 0 .5em;text-align:left}
h2{font-family:"Head",serif;font-weight:normal;font-size:%(sec)sem;line-height:1.1;color:%(c)s;margin:1.1em 0 .3em;page-break-after:avoid;break-after:avoid}
p{margin:0 0 .75em;text-indent:0}
ul,ol{margin:0 0 .9em;padding-left:1.3em}li{margin-bottom:.55em}
img{max-width:100%%}
.banner{margin:0}.banner img{width:100%%;height:auto;display:block}
.photo{margin:.3em 0 .5em}.photo img{width:100%%;height:auto;display:block}
.small{font-size:.78em;line-height:1.35}
.solid{border-left:.25em solid %(c)s;padding-left:.8em;margin:1em 0}.solid p{margin:0}
.box{border:.12em solid %(c)s;padding:.7em .9em;margin:.4em 0 1em}.box p{margin:0}
.go{margin:1.5em 0 0;text-align:center}
.go a{display:inline-block;border:.13em solid %(c)s;color:%(c)s;padding:.5em .8em;margin:0 .2em .5em;text-decoration:none;font-size:.88em}
.tight{margin:.45em 0 0}.tight a{margin:0;padding:.35em .9em}
ol.small{padding-left:2.3em}
.list{list-style:none;padding:0;margin:0}.list li{margin:0;border-bottom:.06em solid #999}.list a{display:block;padding:.6em 0;color:#111;text-decoration:none}
.front{width:88%%;max-width:66vh;margin:0 auto;padding:0;font-size:0;line-height:0;text-align:left}
.front div{white-space:nowrap}.front a{display:inline-block;margin:0;padding:0;border:0;vertical-align:top}.front img{width:100%%;height:auto;display:block;margin:0}
'''
class Spans:
    """Kobo's reader keeps your place with these numbered spans"""
    def __init__(s): s.p=0
    def __call__(s,t):
        s.p+=1; n=[0]
        def one(x):
            if not x.strip(): return x
            n[0]+=1; return f'<span class="koboSpan" id="kobo.{s.p}.{n[0]}">{x}</span>'
        return "".join(x if x.startswith("<") else "".join(one(y) for y in re.findall(r".+?(?:[.!?](?=\s)\s*|$)",x,re.S)) for x in re.split(r"(<[^>]+>)",t) if x)
    def img(s,src,alt): s.p+=1; return f'<span class="koboSpan" id="kobo.{s.p}.1"><img src="{src}" alt="{html.escape(alt,quote=True)}"/></span>'
def xhtml(t): return re.sub(r"<br\s*/?>","<br/>",re.sub(r"&(?!#?\w+;)","&amp;",t))
def page(title,body): return f'''<?xml version="1.0" encoding="utf-8"?>
<!DOCTYPE html>
<html xmlns="http://www.w3.org/1999/xhtml" xmlns:epub="http://www.idpf.org/2007/ops" lang="en" xml:lang="en"><head><title>{html.escape(re.sub("<[^>]+>","",html.unescape(title)))}</title><link rel="stylesheet" type="text/css" href="style.css"/></head><body>{body}</body></html>'''
def slices(png,boxes):
    """cuts the front page into tiles: the top goes to the lead story, each teaser box to its own story"""
    from PIL import Image
    im=Image.open(png).convert("RGB"); W,H=im.size; rows=[]
    for i,b in sorted(enumerate(boxes),key=lambda x:(round(x[1]["y"]/60),x[1]["x"])):
        if rows and abs(rows[-1][0][1]["y"]-b["y"])<50: rows[-1].append((i,b))
        else: rows.append([(i,b)])
    cut=[int(min(b["y"] for _,b in rows[0]))-5]
    for a,z in zip(rows,rows[1:]): cut.append(int((max(b["y"]+b["h"] for _,b in a)+min(b["y"] for _,b in z))/2))
    cut.append(H); out=[[(None,(0,0,W,cut[0]))]]
    for r,(y0,y1) in zip(rows,zip(cut,cut[1:])):
        xs=[0]+[int((a[1]["x"]+a[1]["w"]+z[1]["x"])/2) for a,z in zip(r,r[1:])]+[W]; out.append([(i,(x0,y0,x1,y1)) for (i,_),(x0,x1) in zip(r,zip(xs,xs[1:]))])
    def jpg(box): f=io.BytesIO(); im.crop(box).save(f,"JPEG",quality=92,subsampling=0); return f.getvalue()
    return [[(i,b,jpg(b)) for i,b in row] for row in out], jpg((0,0,W,H))
def make(path,key,rev,day,date,style,e,front_png,boxes,banner,photos,sources):
    font,size,col=LOOK[style]; files={"style.css":CSS%dict(size=size,sec=round(size*.8,2),c=col)}; pics={}; toc=[]; f=e["front"]
    rows,cover=slices(front_png,boxes); pics["cover.jpg"]=cover
    flat=[(sec,s) for sec in e["sections"] for s in sec["stories"]]; n=len(flat)
    k=Spans(); b='<div class="front">'
    for r,row in enumerate(rows):
        b+="<div>"
        for i,(x0,y0,x1,y1),jpg in row:
            to=f["story"] if i is None else f["teasers"][i]["story"]; nm=f"f{r}{'' if i is None else i}.jpg"; pics[nm]=jpg
            b+=f'<a href="s{to}.xhtml" style="width:{(x1-x0)/10.72:.3f}%">{k.img(nm,f["headline"] if i is None else f["teasers"][i]["headline"])}</a>'
        b+="</div>"
    files["front.xhtml"]=page(day,b+f'</div><p class="go tight"><a href="all.xhtml">{k("All stories and lessons")}</a></p>'); order=["front","all"]
    go=lambda k,nxt,label: f'<p class="go"><a href="front.xhtml">{k("Front page")}</a> <a href="all.xhtml">{k("All stories")}</a>'+(f' <a href="{nxt}">{k(label)}</a>' if nxt else "")+"</p>"
    def ban(k,s): nm=f"b-{s['topic']}.jpg"; pics[nm]=banner[s["title"]]; return f'<p class="banner">{k.img(nm,s["title"])}</p>'
    k=Spans(); a=f'<h1>{k("All stories")}</h1>'; no=0
    for sec in e["sections"]:
        a+=f'<h2>{k(sec["title"])}</h2><ul class="list">'
        for s in sec["stories"]: no+=1; a+=f'<li><a href="s{no}.xhtml">{k(f"{no}. "+xhtml(s["headline"]))}</a></li>'
        a+="</ul>"
    a+=f'<h2>{k("Learn")}</h2><ul class="list">'+"".join(f'<li><a href="l{i}.xhtml">{k(xhtml(l["title"]+": "+l["headline"]))}</a></li>' for i,l in enumerate(e["lessons"],1))+f'</ul><p class="go"><a href="front.xhtml">{k("Front page")}</a></p>'
    files["all.xhtml"]=page("All stories",a)
    for i,(sec,s) in enumerate(flat,1):
        k=Spans(); b=ban(k,sec)+f'<h1>{k(f"{i}. "+xhtml(s["headline"]))}</h1>'
        if i in photos: raw,cr=photos[i]; pics[f"p{i}.jpg"]=raw; b+=f'<p class="photo">{k.img(f"p{i}.jpg",s["photo"]["alt"])}</p><p class="small">{k(xhtml(html.escape(s["photo"]["alt"])+" "+re.sub("</?a[^>]*>","",cr)))}</p>'
        b+="".join(f"<p>{k(xhtml(t))}</p>" for t in s["body"])
        if s.get("solid"): b+=f'<div class="solid"><p><strong>{k("How solid is this?")}</strong> {k(xhtml(s["solid"]))}</p></div>'
        b+=f'<p class="small">{k("From "+html.escape(sources(s)))}</p>'+go(k,f"s{i+1}.xhtml" if i<n else "l1.xhtml","Next")
        files[f"s{i}.xhtml"]=page(s["headline"],b); order.append(f"s{i}")
    m=len(e["lessons"])
    for i,l in enumerate(e["lessons"],1):
        k=Spans(); b=ban(k,l)+f'<h1>{k(xhtml(l["headline"]))}</h1>'
        for t in l["body"]:
            if isinstance(t,str): b+=f"<p>{k(xhtml(t))}</p>"
            elif "box" in t: b+=f'<div class="box"><p>{k(xhtml(t["box"]))}</p></div>'
            else: tag="ul" if "list" in t else "ol"; b+=f"<{tag}>"+"".join(f"<li>{k(xhtml(x))}</li>" for x in t.get("list") or t["steps"])+f"</{tag}>"
        files[f"l{i}.xhtml"]=page(l["headline"],b+go(k,f"l{i+1}.xhtml" if i<m else "from.xhtml","Next" if i<m else "The end")); order.append(f"l{i}")
    k=Spans(); files["from.xhtml"]=page("Where these came from",f'<h1>{k("Which ones did you like?")}</h1><p>{k("Tell Claude the numbers and the next paper will lean that way.")}</p><h2>{k("Where these stories came from")}</h2><ol class="small">'+"".join(f'<li><a href="{html.escape(s["source"]["url"],quote=True)}">{k(html.escape(sources(s)))}</a></li>' for _,s in flat)+f'</ol><p class="go"><a href="front.xhtml">{k("Front page")}</a></p>'); order.append("from")
    toc=[("Front page","front.xhtml",[]),("All stories","all.xhtml",[])]; no=0
    for sec in e["sections"]: a=no+1; toc.append((sec["title"],f"s{a}.xhtml",[(f"{a+j}. {s['headline']}",f"s{a+j}.xhtml") for j,s in enumerate(sec["stories"])])); no+=len(sec["stories"])
    toc.append(("Learn","l1.xhtml",[(l["headline"],f"l{i}.xhtml") for i,l in enumerate(e["lessons"],1)])); toc.append(("Where these came from","from.xhtml",[]))
    x=lambda t:html.escape(html.unescape(re.sub("<[^>]+>","",t)))
    files["nav.xhtml"]=page("Contents",'<nav epub:type="toc"><h1>Contents</h1><ol>'+"".join(f'<li><a href="{h}">{x(t)}</a>'+("<ol>"+"".join(f'<li><a href="{u}">{x(q)}</a></li>' for q,u in it)+"</ol>" if it else "")+"</li>" for t,h,it in toc)+"</ol></nav>")
    uid="urn:uuid:"+str(uuid.uuid5(uuid.NAMESPACE_URL,f"https://joshgapat.github.io/daily-paper/{key}")); q=0; pts=""
    for t,h,it in toc:
        q+=1; pts+=f'<navPoint id="n{q}" playOrder="{q}"><navLabel><text>{x(t)}</text></navLabel><content src="{h}"/>'; first=h
        for t2,h2 in it: q+=(h2!=first); pts+=f'<navPoint id="m{q}-{h2[:-6]}" playOrder="{q}"><navLabel><text>{x(t2)}</text></navLabel><content src="{h2}"/></navPoint>'
        pts+="</navPoint>"
    files["toc.ncx"]=f'<?xml version="1.0" encoding="utf-8"?><ncx xmlns="http://www.daisy.org/z3986/2005/ncx/" version="2005-1"><head><meta name="dtb:uid" content="{uid}"/></head><docTitle><text>{day}</text></docTitle><navMap>{pts}</navMap></ncx>'
    items="".join(f'<item id="{o}" href="{o}.xhtml" media-type="application/xhtml+xml"/>' for o in order)+"".join(f'<item id="i{i}" href="{p}" media-type="image/jpeg"'+(' properties="cover-image"' if p=="cover.jpg" else "")+"/>" for i,p in enumerate(pics))
    files["content.opf"]=f'''<?xml version="1.0" encoding="utf-8"?><package xmlns="http://www.idpf.org/2007/opf" version="3.0" unique-identifier="id"><metadata xmlns:dc="http://purl.org/dc/elements/1.1/"><dc:identifier id="id">{uid}</dc:identifier><dc:title>{day}</dc:title><dc:creator>{date}</dc:creator><dc:language>en</dc:language><dc:date>{key}</dc:date><meta property="dcterms:modified">{key}T00:00:{rev:02d}Z</meta><meta name="cover" content="i0"/></metadata><manifest><item id="css" href="style.css" media-type="text/css"/><item id="font" href="head.ttf" media-type="font/ttf"/><item id="ncx" href="toc.ncx" media-type="application/x-dtbncx+xml"/><item id="nav" href="nav.xhtml" media-type="application/xhtml+xml" properties="nav"/>{items}</manifest><spine toc="ncx">{"".join(f'<itemref idref="{o}"/>' for o in order)}</spine></package>'''
    with zipfile.ZipFile(path,"w") as z:
        z.writestr(zipfile.ZipInfo("mimetype"),"application/epub+zip")
        z.writestr("META-INF/container.xml",'<?xml version="1.0"?><container version="1.0" xmlns="urn:oasis:names:tc:opendocument:xmlns:container"><rootfiles><rootfile full-path="OEBPS/content.opf" media-type="application/oebps-package+xml"/></rootfiles></container>',zipfile.ZIP_DEFLATED)
        for nme,d in files.items(): z.writestr("OEBPS/"+nme,d,zipfile.ZIP_DEFLATED)
        z.write(os.path.join(HERE,"..","fonts","book",font+".ttf"),"OEBPS/head.ttf",zipfile.ZIP_DEFLATED)
        for nme,d in pics.items(): z.writestr("OEBPS/"+nme,d)
