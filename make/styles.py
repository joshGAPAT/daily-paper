"""Front pages and section banners. Twelve looks; one is used each day.
front(style, c) and banner(style, title, art) return HTML 1072 px wide (front 1448 px tall, banner 230 px tall)."""
import math, random, re, html as _h
from art import draw, outlined, halo, ART, ANCHOR
W,H=1072,1448
INK="#111"
VB="-60 -24 460 300"      # box that holds any picture
def svg(w,h,body,style="",label=None,vb=None):
    a=f'role="img" aria-label="{_h.escape(label)}"' if label else 'aria-hidden="true"'
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="{vb or f"0 0 {w} {h}"}" {a} style="display:block;{style}">{body}</svg>'
def fit(hi,lo,style,inner):
    """text block whose type shrinks until it fits the space it was given"""
    inner=re.sub(r"(?<=[ >])(\d[\d,.]*-\w+)",r'<span style="white-space:nowrap">\1</span>',inner)   # keep "13-ton" on one line
    return f'<div data-fit="{hi} {lo}" style="overflow:hidden;min-height:0;{style}">{inner}</div>'
def headline(c,hi,lo,h1="",p="",gap=.16,box="flex:1"):
    return fit(hi,lo,box+";display:flex;flex-direction:column;justify-content:center",f'<h1 style="margin:0;font-size:1em;font-weight:400;text-wrap:balance;{h1}">{c["head"]}</h1><p style="margin:{gap}em 0 0;font-size:max(.36em,35px);line-height:1.2;{p}">{c["deck"]}</p>')
def place(cx,cy,s): return f'translate({cx-170*s:.1f},{cy-130*s:.1f}) scale({s})'   # centre a picture on a point
def size(t,hi,room,k): return min(hi, room/(max(len(t),1)*k))                         # font size for one line of svg text
PIX=None   # set by build.py: PIX(svg_body, columns, rows) -> small hard-edged PNG as a data address

# ================= 1 PIXEL ART =================
def _px(name,fill,cut,line,cols): return PIX(f'<g>{outlined(name,fill,cut,5) if line==cut else halo(name,line,5)+draw(name,fill,cut)}</g>',cols,round(cols*300/460))
def _pimg(name,fill,cut,cols,scale,style=""): return f'<img alt="" src="{_px(name,fill,cut,cut,cols)}" style="width:{cols*scale}px;height:{round(cols*300/460)*scale}px;image-rendering:pixelated;display:block;{style}">'
def pixel(c):
    u=8; sky=f'<rect width="1072" height="372" fill="#bfe6ff"/>'
    for x,y in((8,3),(50,6),(104,2)):
        sky+=f'<rect x="{x*u}" y="{y*u}" width="{12*u}" height="{2*u}" fill="#fff"/><rect x="{(x+2)*u}" y="{(y-1)*u}" width="{6*u}" height="{u}" fill="#fff"/><rect x="{(x+4)*u}" y="{(y+2)*u}" width="{10*u}" height="{u}" fill="#fff"/>'
    sky+='<rect y="308" width="1072" height="64" fill="#3f7d20"/><rect y="308" width="1072" height="8" fill="#7fc241"/>'+"".join(f'<rect x="{k*40+(16 if k%2 else 0)}" y="{330+(k%3)*12}" width="8" height="8" fill="#7fc241"/>' for k in range(27))
    a=c["art"]
    scene=f'<div style="position:relative;height:372px;flex:none;overflow:hidden">{svg(1072,372,sky)}{_pimg(a,"#1746a2",INK,60,5,"position:absolute;left:10px;bottom:46px")}{_pimg(a,"#f2b100",INK,60,5,"position:absolute;right:10px;bottom:46px")}{_pimg(a,"#d4213d",INK,92,5,"position:absolute;left:306px;bottom:34px")}</div>'
    q="".join(f'''<div style="width:482px;height:196px;box-sizing:border-box;border:8px solid {INK};background:#fff;padding:14px 12px 12px 14px;display:flex;gap:14px">
<div style="width:140px;flex:none;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:8px">{_pimg(t["art"],col,INK,46,3)}<div style="font-size:36px;line-height:.9;text-align:center;color:{col}">{t["label"]}</div></div>{fit(48,34,"flex:1;height:152px",f'<h2 style="margin:0;font-size:1em;line-height:.9;font-weight:400">{t["headline"]}</h2>')}</div>''' for t,col in zip(c["t"],["#1746a2","#b3121d","#14613f","#8a4b10"]))
    return f'''<div style="width:{W}px;height:{H}px;background:#fff;color:{INK};font-family:'Jersey 10',monospace;font-variant-ligatures:none;display:flex;flex-direction:column;overflow:hidden">
<div style="background:#14245c;color:#fff;padding:34px 48px 18px"><div style="font-family:'Press Start 2P',monospace;font-size:{size(c["day"],100,976,1.0):.0f}px;line-height:1">{c["day"]}</div>
<div style="display:flex;justify-content:space-between;padding-top:22px;font-size:46px;line-height:1"><span>{c["date"]}</span><span style="color:#ffd24a">{c["mins"]} min read</span></div></div>{scene}
<div style="padding:22px 48px 16px;flex:1;min-height:0;display:flex">{headline(c,140,64,"line-height:.8","font-size:max(.34em,46px);line-height:.95")}</div>
<div style="padding:0 48px 40px;display:flex;flex-wrap:wrap;gap:12px;flex:none">{q}</div></div>'''
def b_pixel(t,a):
    g=f'<rect width="1072" height="230" fill="#14245c"/><rect y="184" width="1072" height="46" fill="#3f7d20"/><rect y="184" width="1072" height="8" fill="#7fc241"/>'+"".join(f'<rect x="{k*46+(k%2)*10}" y="{200+(k%3)*9}" width="8" height="8" fill="#7fc241"/>' for k in range(24))
    return f'<div style="position:relative;width:1072px;height:230px;overflow:hidden">{svg(1072,230,g+f"""<text x="48" y="122" font-family="'Press Start 2P'" font-size="{size(t,60,650,1):.0f}" fill="#fff">{t}</text>""")}{_pimg(a,"#f2b100",INK,70,4,"position:absolute;right:36px;bottom:36px")}</div>'

# ================= 2 MEDIEVAL =================
G,R,B_,V="#d9a520","#b3121d","#17418f","#1c6b3a"
def vine(x0,y0,x1,y1,seed,amp=15,step=52):
    L=math.hypot(x1-x0,y1-y0); n=round(L/step); ux,uy=(x1-x0)/L,(y1-y0)/L; nx,ny=-uy,ux
    pt=lambda t,o:(x0+ux*t+nx*o,y0+uy*t+ny*o); d=""; deco=""; s=L/n
    for i in range(n):
        a=amp*(1 if i%2 else -1); p0=pt(i*s,0); c1=pt((i+.33)*s,a*1.3); c2=pt((i+.67)*s,a*1.3); p1=pt((i+1)*s,0)
        d+=(f"M{p0[0]:.1f},{p0[1]:.1f} " if i==0 else "")+f"C{c1[0]:.1f},{c1[1]:.1f} {c2[0]:.1f},{c2[1]:.1f} {p1[0]:.1f},{p1[1]:.1f} "
        lx,ly=pt((i+.5)*s,-a*.35); k=i%4
        if k in(0,2):
            col=[R,B_][(i//2)%2]; deco+="".join(f'<circle cx="{lx+7.5*math.cos(t*math.pi*2/5-1.57):.1f}" cy="{ly+7.5*math.sin(t*math.pi*2/5-1.57):.1f}" r="6" fill="{col}"/>' for t in range(5))+f'<circle cx="{lx:.1f}" cy="{ly:.1f}" r="4.6" fill="{G}"/>'
        else:
            ang=math.degrees(math.atan2(uy,ux))+(60 if a>0 else -60)
            deco+=f'<path d="M0,0 C5,-11 17,-12 25,0 C17,12 5,11 0,0 Z" fill="{V}" transform="translate({lx:.1f},{ly:.1f}) rotate({ang:.0f}) translate(-12,0)"/>'
        gx,gy=pt((i+.02)*s,amp*1.15*(1 if i%2 else -1)); deco+=f'<circle cx="{gx:.1f}" cy="{gy:.1f}" r="4.6" fill="{G}" stroke="{INK}" stroke-width="1.6"/>'
    return f'<path d="{d}" fill="none" stroke="{V}" stroke-width="4"/>'+deco
def _border():
    m=52; b=""
    for x,y,w,h in((16,16,1040,1416),(88,88,896,1272)): b+=f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="none" stroke="{INK}" stroke-width="9"/><rect x="{x}" y="{y}" width="{w}" height="{h}" fill="none" stroke="{G}" stroke-width="5"/>'
    b+=vine(100,m,972,m,1)+vine(100,H-m,972,H-m,2)+vine(m,100,m,H-100,3)+vine(W-m,100,W-m,H-100,4)
    for cx,cy in((m,m),(W-m,m),(m,H-m),(W-m,H-m)):
        b+=f'<rect x="{cx-34}" y="{cy-34}" width="68" height="68" fill="{B_}" stroke="{INK}" stroke-width="3"/><rect x="{cx-27}" y="{cy-27}" width="54" height="54" fill="none" stroke="{G}" stroke-width="4"/>'
        b+="".join(f'<ellipse cx="0" cy="-12" rx="7" ry="11" fill="#fff" transform="translate({cx},{cy}) rotate({a})"/>' for a in range(0,360,90))+f'<circle cx="{cx}" cy="{cy}" r="6" fill="{G}"/>'
    return b
def _medallion(sz,name):
    b=f'<rect width="100" height="100" fill="{INK}"/><rect x="1.4" y="1.4" width="97.2" height="97.2" fill="{G}"/><rect x="6" y="6" width="88" height="88" fill="{B_}" stroke="{INK}"/>'
    for cx,cy,a in((16,16,45),(84,16,135),(84,84,225),(16,84,315)): b+=f'<g transform="translate({cx},{cy}) rotate({a})"><path d="M-6,0 C-2,-8 8,-8 13,0 C8,8 -2,8 -6,0 Z" fill="#fff"/><circle r="2.4" fill="{G}"/></g>'
    b+=f'<circle cx="50" cy="50" r="40" fill="{G}" stroke="{INK}" stroke-width="1.6"/><circle cx="50" cy="50" r="34" fill="{R}" stroke="{INK}" stroke-width="1.4"/><g transform="{place(50,50,.158)}">{draw(name,"#fff",R)}</g>'
    return svg(sz,sz,b,"flex:none",vb="0 0 100 100")
def _initial(sz,letter,bg):
    b=f'<rect width="100" height="100" fill="{INK}"/><rect x="1.4" y="1.4" width="97.2" height="97.2" fill="{G}"/><rect x="6" y="6" width="88" height="88" fill="{bg}" stroke="{INK}"/>'+"".join(f'<circle cx="{x}" cy="{y}" r="3.6" fill="{G}"/>' for x,y in((14,14),(86,14),(86,86),(14,86)))
    return svg(sz,sz,b+f'<text x="50" y="79" text-anchor="middle" font-family="UnifrakturCook" font-weight="700" font-size="88" fill="#fff">{letter}</text>',"flex:none",vb="0 0 100 100")
def _shield(i,name,w=150):
    f=[R,B_,V,"#5b2a86"][i]; p="M6,6 H194 V110 C194,170 150,214 100,234 C50,214 6,170 6,110 Z"
    return svg(w,int(w*1.2),f'<path d="{p}" fill="{f}" stroke="{INK}" stroke-width="10"/><path d="{p}" fill="none" stroke="{G}" stroke-width="5"/><g transform="{place(100,104,.35)}">{draw(name,["#fff",G,"#fff",G][i],f)}</g>',vb="0 0 200 240")
def medieval(c):
    day="".join(f'<span style="color:{R}">{ch}</span>' if ch.isupper() else ch for ch in c["day"])
    sh="".join(f'<div style="width:214px;display:flex;flex-direction:column;align-items:center;gap:6px">{_shield(i,t["art"])}<div style="font-size:32px;line-height:1;font-style:italic">{t["label"]}</div></div>' for i,t in enumerate(c["t"]))
    q="".join(f'<div style="width:418px;display:flex;gap:14px">{_initial(96,t["headline"][0],col)}{fit(36,28,"flex:1;height:118px",f"""<h2 style="margin:0;font-size:1em;line-height:1.06;font-weight:400"><span style="position:absolute;width:1px;height:1px;overflow:hidden">{t["headline"][0]}</span>{t["headline"][1:]}</h2>""")}</div>' for t,col in zip(c["t"],[R,B_,V,"#5b2a86"]))
    return f'''<div style="position:relative;width:{W}px;height:{H}px;background:#fff;color:{INK};font-family:'IM Fell English',serif;overflow:hidden"><div style="position:absolute;inset:0">{svg(W,H,_border())}</div>
<div style="position:absolute;left:110px;top:104px;width:852px;height:1240px;display:flex;flex-direction:column">
<div style="font-family:'UnifrakturCook',serif;font-weight:700;font-size:{size(c["day"],158,840,.52):.0f}px;line-height:.92;text-align:center;white-space:nowrap">{day}</div>
<div style="text-align:center;font-size:33px;line-height:1;font-style:italic;padding:12px 0 14px;border-bottom:3px solid {R}">{c["date_long"]}</div>
<div style="display:flex;gap:26px;margin-top:22px;flex:1;min-height:0;align-items:center">{_medallion(330,c["art"])}{headline(c,104,46,"line-height:.92;letter-spacing:-1px","line-height:1.12",.18,"flex:1;height:100%")}</div>
<div style="display:flex;justify-content:space-between;margin-top:18px">{sh}</div>
<div style="margin-top:20px;border-top:3px solid {R};padding-top:20px;display:flex;flex-wrap:wrap;justify-content:space-between;row-gap:12px">{q}</div></div></div>'''
def b_medieval(t,a):
    b=f'<rect x="8" y="8" width="1056" height="214" fill="none" stroke="{INK}" stroke-width="9"/><rect x="8" y="8" width="1056" height="214" fill="none" stroke="{G}" stroke-width="5"/>'+vine(40,40,1032,40,5)+vine(40,190,1032,190,6)
    b+=f'<rect x="60" y="62" width="952" height="106" fill="#fff"/><circle cx="126" cy="115" r="66" fill="{G}" stroke="{INK}" stroke-width="3"/><circle cx="126" cy="115" r="56" fill="{B_}" stroke="{INK}" stroke-width="3"/><g transform="{place(126,115,.22)}">{draw(a,"#fff",B_)}</g>'
    return svg(1072,230,b+f'<text x="590" y="150" text-anchor="middle" font-family="UnifrakturCook" font-weight="700" font-size="{size(t,104,760,.5):.0f}" fill="{INK}"><tspan fill="{R}">{t[0]}</tspan>{t[1:]}</text>')

# ================= 3 RETRO =================
BR,OR,MU,TE,CR="#3a1c0c","#d1481a","#f0a81c","#1d6f6c","#fdeecb"
def _stripes(base,t=30,x=740,top=14,R1=90,R2=30):
    b=""
    for i,c in enumerate([MU,OR,"#8f2a14",TE]):
        d=i*t+t/2; y=base+d; r1=R1+d; xv=x+r1; r2=R2+4*t-d; yt=top+d
        b+=f'<path d="M-10,{y} H{x} A{r1},{r1} 0 0 0 {xv},{y-r1} V{yt+r2} A{r2},{r2} 0 0 1 {xv+r2},{yt} H1090" fill="none" stroke="{c}" stroke-width="{t+1}"/>'
    return b
def retro(c):
    trail="".join(f'<g transform="translate({96+i*62},{8}) scale(1.14)">{outlined(c["art"],col,CR,4)}</g>' for i,col in enumerate([MU,OR,TE,BR]))
    q="".join(f'<div style="width:536px;height:212px;box-sizing:border-box;background:{bg};color:{fg};padding:22px 26px 18px {48 if i%2==0 else 30}px"><div style="font-family:\'DM Sans\',sans-serif;font-weight:700;font-size:28px;line-height:1;margin-bottom:10px">{t["label"]}</div>{fit(44,32,"height:132px;font-family:Caprasimo,serif",f"""<h2 style="margin:0;font-weight:400;font-size:1em;line-height:1.08">{t["headline"]}</h2>""")}</div>' for i,(t,(bg,fg)) in enumerate(zip(c["t"],[(TE,CR),(MU,BR),("#b83a12","#fff"),(BR,CR)])))
    return f'''<div style="width:{W}px;height:{H}px;background:{CR};color:{BR};display:flex;flex-direction:column;overflow:hidden"><div style="padding:34px 48px 0"><div style="font-family:Shrikhand,serif;font-size:{size(c["day"],146,960,.6):.0f}px;line-height:.98;white-space:nowrap;color:{OR};text-shadow:6px 6px 0 {BR}">{c["day"]}</div>
<div style="display:flex;justify-content:space-between;font-family:'DM Sans',sans-serif;font-weight:700;font-size:31px;padding-top:18px"><span>{c["date"]}</span><span>{c["mins"]} min read</span></div></div>
{svg(1072,424,_stripes(303)+trail,"margin-top:12px;flex:none")}<div style="padding:20px 48px 18px;flex:1;min-height:0;display:flex">{headline(c,98,50,"font-family:Caprasimo,serif;line-height:.98;letter-spacing:-1px","font-family:'DM Sans',sans-serif;font-weight:500;line-height:1.26")}</div><div style="display:flex;flex-wrap:wrap;flex:none">{q}</div></div>'''
def b_retro(t,a):
    f=size(t,112,640,.62)
    return svg(1072,230,f'<rect width="1072" height="230" fill="{CR}"/>'+_stripes(150,20,800,12,40,14)+f'<g transform="{place(930,140,.5)}">{outlined(a,BR,CR,9)}</g><text x="54" y="112" font-family="Shrikhand" font-size="{f:.0f}" fill="{BR}">{t}</text><text x="48" y="106" font-family="Shrikhand" font-size="{f:.0f}" fill="{OR}">{t}</text>')

# ================= 4 COMIC =================
CY,YE,RE,GN="#27a9e1","#ffd21f","#e0262e","#2f9e44"
def _dots(w,h,step,rad,col): return "".join(f'<circle cx="{x+(step/2 if j%2 else 0):.0f}" cy="{y}" r="{rad(x,y):.1f}" fill="{col}"/>' for j,y in enumerate(range(0,h+step,step//2)) for x in range(0,w+step,step) if rad(x,y)>.8)
def _burst(cx,cy,n,r,col): return "".join(f'<path d="M{cx},{cy} L{cx+r*math.cos(a):.0f},{cy+r*math.sin(a):.0f} L{cx+r*math.cos(a+math.pi/n):.0f},{cy+r*math.sin(a+math.pi/n):.0f} Z" fill="{col}"/>' for a in [2*math.pi*k/n for k in range(n)])
def comic(c):
    a=f'<rect width="1000" height="470" fill="{YE}"/>'+_burst(360,300,18,1000,"#ff9d1e")+_dots(1000,470,26,lambda x,y:max(0,(y-280)/26),RE)+f'<g transform="{place(330,262,1.42)}">{outlined(c["art"],CY,INK,6)}</g>'
    lines=c["bubble"].split("|"); n=len(lines); bh=46+48*n; fs=min(42,size(max(lines,key=len),42,340,.56))
    a+=f'<path d="M632,22 H962 Q982,22 982,42 V{bh-2} Q982,{bh+18} 962,{bh+18} H760 L650,{bh+78} L690,{bh+18} H632 Q612,{bh+18} 612,{bh-2} V42 Q612,22 632,22 Z" fill="#fff" stroke="{INK}" stroke-width="7" stroke-linejoin="round"/>'+"".join(f'<text x="797" y="{74+i*48}" text-anchor="middle" font-family="Comic Neue" font-weight="700" font-size="{fs:.0f}" fill="{INK}">{l}</text>' for i,l in enumerate(lines))
    q="".join(f'<div style="width:493px;height:216px;box-sizing:border-box;border:8px solid {INK};background:{bg};color:{fg};padding:12px 20px"><div style="display:inline-block;background:#fff;color:{INK};border:5px solid {INK};padding:3px 14px 4px;font-family:\'Comic Neue\',sans-serif;font-weight:700;font-size:29px;line-height:1.1">{t["label"]}</div>{fit(44,32,"height:128px;margin-top:8px;font-family:Bangers,sans-serif",f"""<h2 style="margin:0;font-weight:400;font-size:1em;line-height:1.02;letter-spacing:1px">{t["headline"]}</h2>""")}</div>' for t,(bg,fg) in zip(c["t"],((CY,INK),(YE,INK),("#c81e26","#fff"),("#1f7a34","#fff"))))
    return f'''<div style="width:{W}px;height:{H}px;box-sizing:border-box;background:#fff;color:{INK};padding:36px;display:flex;flex-direction:column;gap:14px;overflow:hidden"><div style="border:8px solid {INK};background:{RE};color:#fff;display:flex;justify-content:space-between;align-items:center;padding:14px 28px 10px"><div style="font-family:Bangers,sans-serif;font-size:{size(c["day"],128,600,.48):.0f}px;line-height:.95;letter-spacing:3px;text-shadow:6px 6px 0 {INK}">{c["day"]}</div><div style="font-family:'Comic Neue',sans-serif;font-weight:700;font-size:36px;line-height:1.15;text-align:right">{c["date"]}<br>{c["mins"]} min read</div></div>
<div style="border:8px solid {INK};flex:none">{svg(984,462,a,vb="0 0 1000 470")}</div>{headline(c,104,52,"font-family:Bangers,sans-serif;line-height:.98;letter-spacing:1px","font-family:'Comic Neue',sans-serif;font-weight:700;line-height:1.18")}<div style="display:flex;flex-wrap:wrap;gap:14px;flex:none">{q}</div></div>'''
def b_comic(t,a):
    f=size(t,128,600,.5)
    return svg(1072,230,f'<rect width="1072" height="230" fill="{YE}"/>'+_burst(860,120,16,1100,"#ff9d1e")+_dots(1072,230,26,lambda x,y:max(0,(y-120)/20),RE)+f'<g transform="{place(890,116,.72)}">{outlined(a,CY,INK,7)}</g><text x="56" y="152" font-family="Bangers" font-size="{f:.0f}" letter-spacing="3" fill="{INK}">{t}</text><text x="48" y="144" font-family="Bangers" font-size="{f:.0f}" letter-spacing="3" fill="#fff" stroke="{INK}" stroke-width="10" paint-order="stroke">{t}</text><rect x="5" y="5" width="1062" height="220" fill="none" stroke="{INK}" stroke-width="10"/>')

# ================= 5 FIELD JOURNAL =================
SE,MO,OC,RU,SL="#2e2117","#4d6b2f","#b07a1e","#9a4420","#345a78"
def _fern(x,y,L,ang,col=MO,n=15):
    o=f'<g transform="translate({x},{y}) rotate({ang})"><path d="M0,0 C{L*.3:.0f},-10 {L*.7:.0f},-14 {L},0" fill="none" stroke="{col}" stroke-width="4" stroke-linecap="round"/>'
    for i in range(1,n):
        t=i/n; px=L*t; py=-12*math.sin(math.pi*t); l=L*.27*(1-t)**.75+9
        for sg in(-1,1): o+=f'<path d="M0,0 C{l*.3:.0f},{-l*.17:.1f} {l*.8:.0f},{-l*.12:.1f} {l:.0f},0 C{l*.8:.0f},{l*.1:.1f} {l*.3:.0f},{l*.12:.1f} 0,0 Z" fill="{col}" transform="translate({px:.0f},{py:.0f}) rotate({sg*58})"/>'
    return o+'</g>'
def journal(c):
    a=f'<defs><pattern id="hatch" width="7" height="7" patternUnits="userSpaceOnUse" patternTransform="rotate(38)"><rect width="1.9" height="7" fill="{SE}"/></pattern></defs>'
    a+=f'<g transform="{place(470,236,1.62)}">{outlined(c["art"],OC,SE,2)}<g opacity=".5">{halo(c["art"],"url(#hatch)",0).replace("stroke-width=\"0\"","stroke-width=\"1\"")}</g><g>{draw(c["art"],"none",SE)}</g></g>'
    a+=f'<path d="M190,486 H750" stroke="{SE}" stroke-width="3"/>'+"".join(f'<path d="M{190+k*40},{486} v{16 if k%5==0 else 9}" stroke="{SE}" stroke-width="3"/>' for k in range(15))+f'<text x="470" y="548" text-anchor="middle" font-family="Old Standard TT" font-size="36" fill="{SE}">Fig. 1. <tspan font-style="italic">{c["figure"]}</tspan></text>'
    q="".join(f'<div style="width:454px;border-top:3px solid {SE};padding-top:10px"><div style="font-style:italic;font-size:33px;line-height:1;color:{col}">{t["label"]}</div>{fit(39,30,"height:88px;margin-top:6px",f"""<h2 style="margin:0;font-weight:700;font-size:1em;line-height:1.08">{t["headline"]}</h2>""")}</div>' for t,col in zip(c["t"],(SL,RU,MO,"#7d5510")))
    corner="".join(_fern(x,y,L,a_) for x,y,L,a_ in((92,262,196,-88),(92,266,176,-58),(980,262,196,-92),(980,266,176,-122)))
    return f'''<div style="position:relative;width:{W}px;height:{H}px;background:#fff;color:{SE};font-family:'Old Standard TT',serif;overflow:hidden"><div style="position:absolute;inset:0">{svg(W,H,f'<rect x="20" y="20" width="1032" height="1408" fill="none" stroke="{SE}" stroke-width="5"/><rect x="31" y="31" width="1010" height="1386" fill="none" stroke="{SE}" stroke-width="2"/>'+corner)}</div>
<div style="position:absolute;left:66px;top:52px;width:940px;height:1348px;display:flex;flex-direction:column"><div style="text-align:center"><div style="font-style:italic;font-size:{size(c["day"],146,610,.5):.0f}px;line-height:.96">{c["day"]}</div><div style="font-size:34px;line-height:1;margin-top:10px">{c["date"]}</div></div>
<div style="margin-top:12px;flex:none">{svg(940,566,a)}</div>{headline(c,88,46,"font-weight:700;line-height:1;letter-spacing:-1px;text-align:center","line-height:1.2;text-align:center",.14,"flex:1;margin:10px 0")}<div style="display:flex;flex-wrap:wrap;justify-content:space-between;row-gap:10px;flex:none">{q}</div></div></div>'''
def b_journal(t,a):
    return svg(1072,230,f'<path d="M0,14 H1072 M0,216 H1072" stroke="{SE}" stroke-width="5"/><path d="M0,24 H1072 M0,206 H1072" stroke="{SE}" stroke-width="2"/>'+_fern(1042,190,190,-148)+f'<g transform="{place(150,114,.56)}">{outlined(a,OC,SE,4)}</g><text x="560" y="150" text-anchor="middle" font-family="Old Standard TT" font-style="italic" font-size="{size(t,116,560,.48):.0f}" fill="{SE}">{t}</text>')

# ================= 6 BLUEPRINT =================
BP,LN="#123f86","#2c5ba6"
def _grid(w,h): return "".join(f'<path d="M{x},0 V{h}" stroke="{LN}" stroke-width="{3 if k%4==0 else 1.5}"/>' for k,x in enumerate(range(0,w+1,48)))+"".join(f'<path d="M0,{y} H{w}" stroke="{LN}" stroke-width="{3 if k%4==0 else 1.5}"/>' for k,y in enumerate(range(0,h+1,48)))
def blueprint(c):
    s=1.42; ox,oy=390-170*s,214-130*s; b=f'<g transform="translate({ox:.0f},{oy:.0f}) scale({s})">{outlined(c["art"],BP,"#fff",3)}</g>'
    for (ax,ay),ty,t in zip(ANCHOR[c["art"]],(70,206,352),c["callouts"]):
        x,y=ox+ax*s,oy+ay*s; ls=t.split("|")
        b+=f'<circle cx="{x:.0f}" cy="{y:.0f}" r="8" fill="{YE}"/><path d="M{x:.0f},{y:.0f} L720,{ty} H748" fill="none" stroke="{YE}" stroke-width="4"/>'+"".join(f'<text x="760" y="{ty+11+(i-(len(ls)-1)/2)*36:.0f}" font-family="Chakra Petch" font-weight="600" font-size="{size(l,33,236,.56):.0f}" fill="#fff">{l}</text>' for i,l in enumerate(ls))
    b+="".join(f'<g transform="{place(128+i*250,520,.42)}">{outlined(t["art"],BP,"#fff",6)}</g>' for i,t in enumerate(c["t"]))
    q="".join(f'<div style="width:50%;box-sizing:border-box;padding:12px 22px 10px;border-top:4px solid #fff;{"border-right:4px solid #fff;" if i%2==0 else ""}"><div style="font-weight:600;font-size:29px;line-height:1.05;color:{YE}">{t["label"]}</div>{fit(38,29,"height:124px;margin-top:4px",f"""<h2 style="margin:0;font-weight:600;font-size:1em;line-height:1.08">{t["headline"]}</h2>""")}</div>' for i,t in enumerate(c["t"]))
    return f'''<div style="position:relative;width:{W}px;height:{H}px;background:{BP};color:#fff;font-family:'Chakra Petch',sans-serif;overflow:hidden"><div style="position:absolute;inset:0">{svg(W,H,_grid(W,H))}</div><div style="position:absolute;inset:28px;box-sizing:border-box;border:5px solid #fff;display:flex;flex-direction:column">
<div style="display:flex;justify-content:space-between;align-items:flex-end;padding:18px 26px 14px;border-bottom:4px solid #fff;background:{BP}"><div style="font-weight:700;font-size:{size(c["day"],116,600,.6):.0f}px;line-height:.95">{c["day"]}</div><div style="font-weight:600;font-size:34px;line-height:1.2;text-align:right">{c["date"]}<br>{c["mins"]} min read</div></div>
{svg(1006,598,b,"flex:none")}<div style="background:{BP};border-top:4px solid #fff;padding:14px 26px;flex:1;min-height:0;display:flex">{headline(c,84,42,"font-weight:700;line-height:1;letter-spacing:-1px","font-weight:500;font-size:max(.36em,32px);line-height:1.2",.12)}</div><div style="background:{BP};display:flex;flex-wrap:wrap;flex:none">{q}</div></div></div>'''
def b_blueprint(t,a):
    return svg(1072,230,f'<rect width="1072" height="230" fill="{BP}"/>'+_grid(1072,230)+f'<rect x="14" y="14" width="1044" height="202" fill="none" stroke="#fff" stroke-width="5"/><text x="52" y="150" font-family="Chakra Petch" font-weight="700" font-size="{size(t,104,630,.6):.0f}" fill="#fff">{t}</text><g transform="{place(890,116,.68)}">{outlined(a,BP,"#fff",5)}</g>')

# ================= 7 TRADING CARD =================
ELE=[("#c2410c","#ffe3c4"),("#1d4ed8","#d6e6ff"),("#15803d","#d6f5dd"),("#7e22ce","#ecdcff")]
def _gem(x,y,r,col): return f'<path d="M{x},{y-r} L{x+r*.86:.0f},{y-r*.4:.0f} V{y+r*.4:.0f} L{x},{y+r} L{x-r*.86:.0f},{y+r*.4:.0f} V{y-r*.4:.0f} Z" fill="{col}" stroke="{INK}" stroke-width="5"/><path d="M{x},{y-r*.6:.0f} L{x+r*.5:.0f},{y-r*.22:.0f} L{x},{y} L{x-r*.5:.0f},{y-r*.22:.0f} Z" fill="#fff" opacity=".55"/>'
def card(c):
    f=f'<defs><linearGradient id="foil" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#ffcf3f"/><stop offset=".3" stop-color="#ff7ab8"/><stop offset=".6" stop-color="#6fc8ff"/><stop offset="1" stop-color="#8df0a8"/></linearGradient></defs><rect width="{W}" height="{H}" fill="{INK}"/><rect x="14" y="14" width="1044" height="1420" rx="46" fill="#e2a814"/><rect x="36" y="36" width="1000" height="1376" rx="30" fill="#fff6dc" stroke="{INK}" stroke-width="6"/>'
    a=f'<rect width="944" height="470" fill="url(#foil)"/>'+"".join(f'<path d="M472,250 L{472+900*math.cos(t):.0f},{250+900*math.sin(t):.0f} L{472+900*math.cos(t+.11):.0f},{250+900*math.sin(t+.11):.0f} Z" fill="#fff" opacity=".42"/>' for t in [k*math.pi/12 for k in range(24)])+f'<g transform="{place(472,238,1.55)}">{outlined(c["art"],"#c2410c",INK,6)}</g>'+"".join(f'<path d="M{x},{y-s} Q{x},{y} {x+s},{y} Q{x},{y} {x},{y+s} Q{x},{y} {x-s},{y} Q{x},{y} {x},{y-s} Z" fill="#fff" stroke="{INK}" stroke-width="3"/>' for x,y,s in((96,92,40),(850,110,52),(826,390,34),(120,372,48)))
    q="".join(f'''<div style="display:flex;gap:16px;align-items:center;padding:11px 0;border-top:4px solid {INK}">{svg(108,82,f'<rect x="3" y="3" width="102" height="76" rx="14" fill="{lt}" stroke="{col}" stroke-width="6"/><g transform="{place(54,41,.2)}">{draw(t["art"],col,lt)}</g>',"flex:none")}<div style="width:166px;flex:none;font-weight:700;font-size:30px;line-height:1;color:{col}">{t["label"]}</div>{fit(39,29,"flex:1;height:86px;display:flex;align-items:center",f"""<h2 style="margin:0;font-weight:700;font-size:1em;line-height:1.08">{t["headline"]}</h2>""")}</div>''' for t,(col,lt) in zip(c["t"],ELE))
    return f'''<div style="position:relative;width:{W}px;height:{H}px;color:{INK};font-family:'DM Sans',sans-serif;overflow:hidden"><div style="position:absolute;inset:0">{svg(W,H,f)}</div><div style="position:absolute;left:64px;top:52px;width:944px;height:1344px;display:flex;flex-direction:column">
<div style="display:flex;align-items:center;justify-content:space-between"><div style="font-family:Caprasimo,serif;font-size:{size(c["day"],92,560,.58):.0f}px;line-height:1.05">{c["day"]}</div><div style="display:flex;align-items:center;gap:14px;font-weight:700;font-size:32px;text-align:right;line-height:1.1"><span>{c["date"]}</span>{svg(104,104,_gem(52,52,46,"#c2410c")+f'<text x="52" y="70" text-anchor="middle" font-family="DM Sans" font-weight="700" font-size="44" fill="#fff" stroke="{INK}" stroke-width="6" paint-order="stroke">{c["mins"]}</text>')}</div></div>
<div style="border:7px solid {INK};flex:none;margin-top:6px">{svg(930,463,a,vb="0 0 944 470")}</div><div style="align-self:center;background:#e2a814;border:5px solid {INK};padding:3px 30px;margin-top:-26px;font-weight:700;font-size:30px;position:relative;z-index:1">{c["figure"]}</div>
<div style="flex:1;min-height:0;display:flex;padding:6px 0">{headline(c,86,42,"font-family:Caprasimo,serif;line-height:1;letter-spacing:-1px","font-weight:500;font-size:max(.36em,33px);line-height:1.22",.12)}</div><div style="flex:none">{q}</div></div></div>'''
def b_card(t,a):
    b=f'<rect width="1072" height="230" rx="30" fill="{INK}"/><rect x="8" y="8" width="1056" height="214" rx="24" fill="#e2a814"/><rect x="24" y="24" width="1024" height="182" rx="14" fill="#fff6dc" stroke="{INK}" stroke-width="5"/><rect x="742" y="27" width="303" height="176" fill="#ffd9a8"/>'+"".join(f'<path d="M894,115 L{894+148*math.cos(k*math.pi/8):.0f},{115+84*math.sin(k*math.pi/8):.0f} L{894+148*math.cos(k*math.pi/8+.18):.0f},{115+84*math.sin(k*math.pi/8+.18):.0f} Z" fill="#fff" opacity=".7"/>' for k in range(16))
    return svg(1072,230,b+f'<path d="M740,24 V206" stroke="{INK}" stroke-width="6"/><g transform="{place(894,115,.56)}">{outlined(a,"#c2410c",INK,7)}</g><text x="56" y="146" font-family="Caprasimo" font-size="{size(t,96,650,.6):.0f}" fill="{INK}">{t}</text>')

# ================= 8 PUNK ZINE =================
PK,BL="#ff2f86","#1b3fd6"
RAN=[("Bowlby One","#111","#fff"),("Special Elite","#fff","#111"),("Abril Fatface",PK,"#fff"),("Rubik Mono One","#ffe23d","#111"),("Bowlby One","#1b3fd6","#fff"),("Permanent Marker","#fff",PK),("Bangers","#111","#ffe23d")]
def _ransom(t,fs,room,seed=3):
    rnd=random.Random(seed+len(t)); out=""
    fs=min(fs,room/(len(t)*.98))
    for i,ch in enumerate(t):
        if ch==" ": out+=f'<span style="display:inline-block;width:{fs*.4:.0f}px"></span>'; continue
        fam,bg,fg=RAN[(i*3+seed)%len(RAN)]
        out+=f'<span style="display:inline-flex;align-items:center;justify-content:center;width:{fs*(.92 if ch.isupper() or ch in "mwMW" else .84):.0f}px;height:{fs*1.12:.0f}px;margin:0 {fs*.02:.0f}px;background:{bg};color:{fg};border:4px solid {INK};font-family:\'{fam}\',serif;font-size:{fs*(.62 if fam=="Rubik Mono One" else .8):.0f}px;line-height:1;transform:rotate({rnd.uniform(-7,7):.1f}deg) translateY({rnd.uniform(-7,7):.0f}px)">{ch}</span>'
    return out
def _riso(name,cx,cy,s,w,h):
    """two inks printed slightly out of line, one of them in dots"""
    return f'<defs><pattern id="ht" width="9" height="9" patternUnits="userSpaceOnUse" patternTransform="rotate(30)"><circle cx="4.5" cy="4.5" r="3" fill="{BL}"/></pattern></defs><g transform="{place(cx,cy,s)}">{draw(name,PK,"#fff")}</g><g transform="{place(cx+12*s/1.4,cy-10*s/1.4,s)}" style="mix-blend-mode:multiply">{halo(name,"url(#ht)",0).replace("stroke-width=\"0\"","stroke-width=\"1\"")}</g><g transform="{place(cx+12*s/1.4,cy-10*s/1.4,s)}">{draw(name,"none",BL)}</g>'
def _tape(x,y,w,a,col="#ffe23d"): return f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:46px;background:{col};opacity:.88;transform:rotate({a}deg)"></div>'
def _torn(w,h,seed=1,step=26,j=9):
    r=random.Random(seed); p=[(x,r.uniform(0,j)) for x in range(0,w+1,step)]+[(w-r.uniform(0,j),y) for y in range(step,h-step+1,step)]+[(x,h-r.uniform(0,j)) for x in range(w,-1,-step)]+[(r.uniform(0,j),y) for y in range(h-step,step-1,-step)]
    return "polygon("+",".join(f"{x:.0f}px {y:.0f}px" for x,y in p)+")"
def zine(c):
    spl="".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{col}"/>' for x,y,r,col in [(random.Random(k).uniform(0,1072),random.Random(k+99).uniform(230,1448),random.Random(k+7).uniform(2,9),[INK,PK,BL][k%3]) for k in range(70)])
    rays=_burst(640,470,20,900,"#ffd5e6")
    q="".join(f'<div style="position:relative;width:478px;height:196px;transform:rotate({r}deg);background:{INK};clip-path:{_torn(478,196,i+4)}"><div style="position:absolute;inset:5px;background:{bg};color:{fg};clip-path:{_torn(468,186,i+4)};padding:20px 24px 14px;box-sizing:border-box"><div style="font-family:\'Permanent Marker\',cursive;font-size:32px;line-height:1;color:{lab}">{t["label"]}</div>{fit(38,28,"height:112px;margin-top:8px;font-family:\'Special Elite\',monospace",f"""<h2 style="margin:0;font-weight:400;font-size:1em;line-height:1.1">{t["headline"]}</h2>""")}</div></div>' for i,(t,(bg,fg,lab,r)) in enumerate(zip(c["t"],(("#fff",INK,PK,-1.6),("#ffe23d",INK,BL,1.3),(PK,INK,"#fff",1.2),("#fff",INK,BL,-1.4)))))
    return f'''<div style="position:relative;width:{W}px;height:{H}px;background:#fff;color:{INK};overflow:hidden"><div style="position:absolute;inset:0">{svg(W,H,rays+spl)}</div>
<div style="position:absolute;left:40px;top:34px;width:992px;text-align:center;white-space:nowrap">{_ransom(c["day"],130,980)}</div>
<div style="position:absolute;left:52px;top:204px;background:{INK};color:#fff;font-family:'Special Elite',monospace;font-size:34px;line-height:1;padding:14px 20px 8px;transform:rotate(-2deg)">{c["date"]}</div><div style="position:absolute;right:52px;top:206px;font-family:'Permanent Marker',cursive;font-size:40px;line-height:1;color:{BL};transform:rotate(3deg)">{c["mins"]} min read</div>
<div style="position:absolute;left:136px;top:262px">{svg(800,480,_riso(c["art"],400,240,1.62,800,480))}</div>
<div style="position:absolute;left:50px;top:742px;width:972px;height:262px;display:flex;background:#fff;border:6px solid {INK};box-sizing:border-box;padding:12px 26px;transform:rotate(-.8deg)">{headline(c,96,42,"font-family:'Bowlby One',sans-serif;line-height:1;letter-spacing:-1px","font-family:'Special Elite',monospace;font-size:max(.34em,33px);line-height:1.16",.14)}</div>{_tape(30,722,170,-18)}{_tape(900,712,150,16,"#8fd3ff")}
<div style="position:absolute;left:46px;top:1022px;width:980px;display:flex;flex-wrap:wrap;justify-content:space-between;row-gap:8px">{q}</div></div>'''
def b_zine(t,a):
    return f'<div style="position:relative;width:1072px;height:230px;background:#fff;overflow:hidden">{svg(1072,230,_burst(890,115,18,900,"#ffd5e6")+_riso(a,900,118,.66,1072,230),"position:absolute;inset:0")}<div style="position:absolute;left:30px;top:50px;white-space:nowrap">{_ransom(t,112,690,5)}</div><div style="position:absolute;inset:0;border:7px solid {INK};box-sizing:border-box"></div></div>'

# ================= 9 OLD DESKTOP =================
GY="#c6c6c6"
def _win(x,y,w,h,title,inner,bar="#1a2f8f",z=1):
    return f'''<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;box-sizing:border-box;background:{GY};border:4px solid;border-color:#fff {INK} {INK} #fff;outline:3px solid {INK};padding:6px;display:flex;flex-direction:column;z-index:{z}"><div style="background:{bar};color:#fff;font-family:Silkscreen,monospace;font-weight:700;font-size:31px;line-height:1;padding:9px 12px 11px;display:flex;justify-content:space-between;align-items:center;flex:none"><span style="white-space:nowrap;overflow:hidden">{title}</span><span style="display:flex;gap:6px;flex:none">{"".join(f'<span style="width:32px;height:32px;background:{GY};border:3px solid;border-color:#fff {INK} {INK} #fff;box-sizing:border-box;color:{INK};font-size:22px;line-height:22px;text-align:center">{ch}</span>' for ch in ("_","x"))}</span></div><div style="flex:1;min-height:0;margin-top:6px;background:#fff;border:3px solid;border-color:{INK} #fff #fff {INK};box-sizing:border-box;overflow:hidden;display:flex">{inner}</div></div>'''
def desktop(c):
    ic="".join(f'<div style="width:190px;display:flex;flex-direction:column;align-items:center;gap:6px">{_pimg(t["art"],col,INK,46,3)}<div style="font-size:36px;line-height:.9;color:#fff;background:#0b5a5a;padding:3px 8px;text-align:center">{t["label"]}</div></div>' for t,col in zip(c["t"],("#ff8a1f","#ffd21f","#7fd3ff","#ff7ab8")))
    pop="".join(_win(x,y,w,h,t["label"],fit(47,34,"flex:1;padding:12px 16px",f'<h2 style="margin:0;font-weight:400;font-size:1em;line-height:.92">{t["headline"]}</h2>'),bar,3) for t,(x,y,w,h,bar) in zip(c["t"],((36,968,492,206,"#a3164a"),(548,968,488,206,"#1a6b3a"),(36,1186,492,186,"#8a4b00"),(548,1186,488,186,"#5b2a86"))))
    return f'''<div style="position:relative;width:{W}px;height:{H}px;background:#0f7a7a;color:{INK};font-family:VT323,monospace;overflow:hidden"><div style="position:absolute;left:36px;top:30px;width:1000px;display:flex;justify-content:space-between">{ic}</div>
{_win(36,180,1000,410,c["day"]+".bmp",f'<div style="flex:1;background:#ffe9a8;display:flex;align-items:center;justify-content:center">{_pimg(c["art"],"#e0262e",INK,92,5)}</div>',"#1a2f8f",1)}
{_win(76,560,920,396,c["date"]+".txt",f'<div style="flex:1;min-width:0;padding:6px 24px 8px;display:flex">{headline(c,124,56,"line-height:.8","font-size:max(.36em,46px);line-height:.94",.1)}</div>',"#3a3a3a",2)}{pop}
<div style="position:absolute;left:0;bottom:0;width:{W}px;height:64px;background:{GY};border-top:4px solid #fff;outline:3px solid {INK};display:flex;align-items:center;justify-content:space-between;padding:0 14px;box-sizing:border-box;z-index:5;font-family:Silkscreen,monospace"><span style="border:4px solid;border-color:#fff {INK} {INK} #fff;padding:4px 18px 8px;font-size:30px;font-weight:700;line-height:1">Read</span><span style="border:4px solid;border-color:{INK} #fff #fff {INK};padding:4px 18px 8px;font-size:28px;line-height:1">{c["mins"]} min</span></div></div>'''
def b_desktop(t,a):
    return f'<div style="position:relative;width:1072px;height:230px;background:#0f7a7a;font-family:VT323,monospace;overflow:hidden">{_win(20,16,1032,198,t+".exe",f"""<div style="flex:1;display:flex;align-items:center;justify-content:space-between;padding:0 30px;background:#ffe9a8"><span style="font-size:{size(t,112,640,.42):.0f}px;line-height:.8;white-space:nowrap">{t}</span>{_pimg(a,"#e0262e",INK,38,3)}</div>""")}</div>'

# ================= 10 PSYCHEDELIC POSTER =================
P1,P2,P3,P4,P5="#5a1a8c","#ff5a1f","#ffc21a","#e6277e","#0f8f86"
def _waves(w,h,cx,cy,n,cols,step=46,k=7,amp=20,rot=.35):
    o=""
    for i in range(n,0,-1):
        r=i*step; pts=[]
        for a in range(0,361,4):
            t=math.radians(a); rr=r+amp*math.sin(k*t+i*rot)*min(1,i/3); pts.append(f"{cx+rr*math.cos(t):.0f},{cy+rr*.86*math.sin(t):.0f}")
        o+=f'<polygon points="{" ".join(pts)}" fill="{cols[i%len(cols)]}"/>'
    return o
def _arch(t,cx,y,fs,room,fill,stroke,bend=1.0,uid="a"):
    """letters that swell toward the middle, like a 1960s concert poster"""
    n=len(t); fs=min(fs,room/(n*.6)); w=fs*.6; x0=cx-w*n/2+w/2; o=""
    for i,ch in enumerate(t):
        u=(i-(n-1)/2)/max((n-1)/2,1); sy=1+.62*bend*(1-u*u); o+=f'<g transform="translate({x0+i*w:.1f},{y+26*u*u:.0f}) scale(1.06,{sy:.2f}) rotate({u*5:.1f})"><text text-anchor="middle" font-family="Modak" font-size="{fs:.0f}" fill="{fill}" stroke="{stroke}" stroke-width="{fs*.09:.0f}" stroke-linejoin="round" paint-order="stroke">{ch}</text></g>'
    return o
def psych(c):
    bg=f'<rect width="{W}" height="{H}" fill="{P1}"/>'+_waves(W,H,536,520,24,[P2,P3,P4,P1])
    bg+=f'<circle cx="536" cy="520" r="232" fill="{P3}" stroke="{P1}" stroke-width="10"/>'+"".join(f'<path d="M536,520 m0,-232 q22,-34 0,-62 q-22,28 0,62" fill="{P5}" stroke="{P1}" stroke-width="5" transform="rotate({a} 536 520)"/>' for a in range(0,360,20))+f'<g transform="{place(536,520,1.12)}">{outlined(c["art"],P5,P1,7)}</g>'
    bg+=_arch(c["day"],536,196,178,930,"#fff6dc",P1,.62)
    q="".join(f'<div style="width:474px;height:166px;box-sizing:border-box;border-radius:44px;border:7px solid {P1};background:{bg_};color:{fg};padding:13px 28px 10px"><div style="font-family:Shrikhand,serif;font-size:31px;line-height:1">{t["label"]}</div>{fit(36,27,"height:96px;margin-top:6px;font-family:\'DM Sans\',sans-serif",f"""<h2 style="margin:0;font-weight:700;font-size:1em;line-height:1.12">{t["headline"]}</h2>""")}</div>' for t,(bg_,fg) in zip(c["t"],((P5,"#fff"),(P3,"#33084f"),("#fff6dc","#33084f"),("#b8145c","#fff"))))
    return f'''<div style="position:relative;width:{W}px;height:{H}px;overflow:hidden;color:#33084f"><div style="position:absolute;inset:0">{svg(W,H,bg)}</div>
<div style="position:absolute;left:0;top:238px;width:{W}px;display:flex;justify-content:space-between;padding:0 40px;box-sizing:border-box;font-family:Shrikhand,serif;font-size:33px;line-height:1"><span style="background:#fff6dc;border:5px solid {P1};border-radius:40px;padding:9px 22px 11px">{c["date"]}</span><span style="background:#fff6dc;border:5px solid {P1};border-radius:40px;padding:9px 22px 11px">{c["mins"]} min read</span></div>
<div style="position:absolute;left:40px;top:786px;width:992px;height:284px;box-sizing:border-box;background:#fff6dc;border:8px solid {P1};border-radius:70px;padding:12px 44px;display:flex">{headline(c,88,42,"font-family:Shrikhand,serif;line-height:1;text-align:center","font-family:'DM Sans',sans-serif;font-weight:700;font-size:max(.36em,32px);line-height:1.2;text-align:center",.12)}</div>
<div style="position:absolute;left:44px;top:1084px;width:984px;display:flex;flex-wrap:wrap;justify-content:space-between;row-gap:10px">{q}</div></div>'''
def b_psych(t,a):
    return svg(1072,230,f'<rect width="1072" height="230" fill="{P1}"/>'+_waves(1072,230,900,115,24,[P2,P3,P4,P1],50)+f'<circle cx="900" cy="115" r="98" fill="{P3}" stroke="{P1}" stroke-width="8"/><g transform="{place(900,115,.46)}">{outlined(a,P5,P1,9)}</g>'+_arch(t,390,148,128,690,"#fff6dc",P1,.42))

# ================= 11 ARCADE CARPET =================
AC="#14104a"; NE=["#ff3fa4","#25d0e8","#ffe03a","#57e05a","#ff7a2e"]
def _carpet(w,h,seed=5,n=70):
    r=random.Random(seed); o=f'<rect width="{w}" height="{h}" fill="{AC}"/>'; spots=[]
    for k in range(n*6):
        if len(spots)>=n: break
        x,y=r.uniform(0,w),r.uniform(0,h)
        if all((x-a)**2+(y-b)**2>92**2 for a,b in spots): spots.append((x,y))
    for k,(x,y) in enumerate(spots):
        c=NE[k%5]; c2=NE[(k+2)%5]; rot=r.uniform(0,360); s=r.uniform(.8,1.25); T=f'transform="translate({x:.0f},{y:.0f}) rotate({rot:.0f}) scale({s:.2f})"'
        o+=[f'<path {T} d="M-44,0 q11,-26 22,0 t22,0 t22,0 t22,0" fill="none" stroke="{c}" stroke-width="9" stroke-linecap="round"/>',
            f'<path {T} d="M0,-30 L28,20 H-28 Z" fill="none" stroke="{c}" stroke-width="9" stroke-linejoin="round"/>',
            f'<g {T}><circle r="24" fill="{c}"/><ellipse rx="42" ry="12" fill="none" stroke="{c2}" stroke-width="7"/></g>',
            f'<path {T} d="M8,-38 L-20,6 H0 L-8,38 L22,-8 H2 Z" fill="{c}"/>',
            f'<path {T} d="M0,-34 L9,-10 L34,-10 L14,6 L21,31 L0,16 L-21,31 L-14,6 L-34,-10 L-9,-10 Z" fill="{c}"/>',
            f'<g {T}><circle cx="-18" r="8" fill="{c}"/><circle cx="6" cy="-10" r="6" fill="{c2}"/><circle cx="20" cy="12" r="9" fill="{c}"/></g>'][k%6]
    return o
def arcade(c):
    q="".join(f'<div style="width:478px;height:196px;box-sizing:border-box;background:#fff;border:9px solid {col};box-shadow:0 0 0 5px {INK};border-radius:26px;padding:12px 18px;display:flex;gap:14px;align-items:center"><div style="flex:none">{svg(116,88,f"""<g>{outlined(t["art"],col,INK,9)}</g>""",vb="-70 -30 480 330")}<div style="font-family:Bungee,Bangers,sans-serif;font-size:27px;line-height:1;text-align:center;margin-top:8px;max-width:130px">{t["label"]}</div></div>{fit(38,28,"flex:1;height:150px;display:flex;align-items:center",f"""<h2 style="margin:0;font-weight:700;font-size:1em;line-height:1.1">{t["headline"]}</h2>""")}</div>' for t,col in zip(c["t"],NE))
    f=size(c["day"],150,900,.62)
    return f'''<div style="position:relative;width:{W}px;height:{H}px;overflow:hidden;color:{INK};font-family:'DM Sans',sans-serif"><div style="position:absolute;inset:0">{svg(W,H,_carpet(W,H)+f'<g transform="{place(536,446,1.5)}">{halo(c["art"],"#fff",15)}{halo(c["art"],INK,9)}{outlined(c["art"],"#ffe03a",INK,3)}</g>')}</div>
<div style="position:absolute;left:36px;top:32px;width:1000px;box-sizing:border-box;background:#ffe03a;border:9px solid {INK};border-radius:30px;padding:14px 28px 12px;display:flex;justify-content:space-between;align-items:center"><span style="font-family:Bangers,sans-serif;font-size:{min(f,128):.0f}px;line-height:.95;letter-spacing:4px;color:#ff3fa4;-webkit-text-stroke:12px {INK};paint-order:stroke fill">{c["day"]}</span><span style="font-weight:700;font-size:33px;line-height:1.2;text-align:right">{c["date"]}<br>{c["mins"]} min read</span></div>
<div style="position:absolute;left:36px;top:690px;width:1000px;height:300px;box-sizing:border-box;background:#fff;border:9px solid {INK};border-radius:30px;padding:10px 32px;display:flex">{headline(c,96,44,"font-family:Bangers,sans-serif;line-height:.98;letter-spacing:1px","font-weight:500;font-size:max(.36em,33px);line-height:1.22",.12)}</div>
<div style="position:absolute;left:44px;top:1010px;width:984px;display:flex;flex-wrap:wrap;justify-content:space-between;row-gap:16px">{q}</div></div>'''
def b_arcade(t,a):
    f=size(t,120,560,.5)
    return svg(1072,230,_carpet(1072,230,8,22)+f'<rect x="28" y="38" width="660" height="154" rx="26" fill="#ffe03a" stroke="{INK}" stroke-width="9"/><text x="358" y="{115+f*.36:.0f}" text-anchor="middle" font-family="Bangers" font-size="{f:.0f}" letter-spacing="3" fill="#ff3fa4" stroke="{INK}" stroke-width="11" stroke-linejoin="round" paint-order="stroke">{t}</text><g transform="{place(880,115,.66)}">{halo(a,"#fff",22)}{halo(a,INK,12)}{outlined(a,"#25d0e8",INK,3)}</g>')

# ================= 12 TAROT =================
NV,GO,IV="#16213f","#d8a52b","#fbf3df"
def _sunrays(cx,cy,r0,r1,n,col,wavy=True):
    o=""
    for k in range(n):
        a=360*k/n
        if k%2==0 or not wavy: o+=f'<path d="M-11,{-r0} L0,{-r1} L11,{-r0} Z" fill="{col}" transform="translate({cx},{cy}) rotate({a:.1f})"/>'
        else: o+=f'<path d="M-9,{-r0} q-14,{-(r1-r0)*.3:.0f} 0,{-(r1-r0)*.5:.0f} t0,{-(r1-r0)*.42:.0f} q16,{(r1-r0)*.3:.0f} 6,{(r1-r0)*.48:.0f} t3,{(r1-r0)*.44:.0f} Z" fill="{col}" transform="translate({cx},{cy}) rotate({a:.1f})"/>'
    return o
def _star(x,y,s,col): return f'<path d="M{x},{y-s} Q{x},{y} {x+s},{y} Q{x},{y} {x},{y+s} Q{x},{y} {x-s},{y} Q{x},{y} {x},{y-s} Z" fill="{col}"/>'
def _moon(x,y,r,col,flip=1): return f'<path d="M{x},{y-r} A{r},{r} 0 1 {1 if flip>0 else 0} {x},{y+r} A{r*1.25:.1f},{r*1.25:.1f} 0 0 {0 if flip>0 else 1} {x},{y-r} Z" fill="{col}"/>'
def tarot(c):
    b=f'<rect width="{W}" height="{H}" fill="{NV}"/><rect x="22" y="22" width="1028" height="1404" rx="34" fill="none" stroke="{GO}" stroke-width="7"/><rect x="38" y="38" width="996" height="1372" rx="24" fill="none" stroke="{GO}" stroke-width="3"/>'
    r=random.Random(4); b+="".join(_star(r.uniform(70,1002),r.uniform(230,740),r.choice([7,10,16,22]),GO if k%3 else "#fff") for k in range(34))
    b+=f'<circle cx="536" cy="478" r="258" fill="{NV}"/>'+_sunrays(536,478,206,282,32,GO)+f'<circle cx="536" cy="478" r="206" fill="{IV}" stroke="{GO}" stroke-width="8"/><circle cx="536" cy="478" r="190" fill="none" stroke="{NV}" stroke-width="3"/><g transform="{place(536,478,.98)}">{outlined(c["art"],"#b3202c",NV,4)}</g>'+_moon(158,478,58,"#fff",-1)+_moon(914,478,58,"#fff",1)
    cor="".join(f'<g transform="translate({x},{y}) scale({sx},{sy})"><path d="M0,0 H96 M0,0 V96 M12,12 C60,12 80,40 60,60 C40,80 12,60 12,12" fill="none" stroke="{GO}" stroke-width="5"/><circle cx="46" cy="44" r="8" fill="{GO}"/></g>' for x,y,sx,sy in((54,54,1,1),(1018,54,-1,1)))
    NU=("I","II","III","IV")
    q="".join(f'<div style="width:464px;height:170px;box-sizing:border-box;border:4px solid {GO};border-radius:16px;padding:12px 16px;display:flex;gap:14px;align-items:center;background:{NV}"><div style="flex:none;width:112px;text-align:center">{svg(112,78,f"""<g>{outlined(t["art"],col,IV,7)}</g>""",vb="-70 -30 480 330")}<div style="font-family:\'Cinzel Decorative\',serif;font-weight:700;font-size:25px;line-height:1;color:{GO};margin-top:8px">{NU[i]}</div></div><div style="flex:1;min-width:0"><div style="font-style:italic;font-size:30px;line-height:1;color:{GO}">{t["label"]}</div>{fit(34,26,"height:100px;margin-top:4px",f"""<h2 style="margin:0;font-weight:400;font-size:1em;line-height:1.1">{t["headline"]}</h2>""")}</div></div>' for i,(t,col) in enumerate(zip(c["t"],("#b3202c","#1d7a6c","#c2741a","#5a4aa8"))))
    return f'''<div style="position:relative;width:{W}px;height:{H}px;overflow:hidden;color:{IV};font-family:'Old Standard TT',serif"><div style="position:absolute;inset:0">{svg(W,H,b+cor)}</div>
<div style="position:absolute;left:120px;top:58px;width:832px;text-align:center"><div style="font-family:'Cinzel Decorative',serif;font-weight:900;font-size:{size(c["day"],104,820,.74):.0f}px;line-height:1.05;color:{GO};white-space:nowrap">{c["day"]}</div><div style="font-size:33px;line-height:1.2;font-style:italic">{c["date"]}</div></div>
<div style="position:absolute;left:64px;top:772px;width:944px;height:258px;box-sizing:border-box;background:{IV};color:{NV};border:6px solid {GO};border-radius:18px;padding:8px 34px;display:flex">{headline(c,82,40,"font-weight:700;line-height:1;text-align:center;letter-spacing:-1px","font-size:max(.38em,33px);line-height:1.18;text-align:center",.12)}</div>
<div style="position:absolute;left:64px;top:1044px;width:944px;display:flex;flex-wrap:wrap;justify-content:space-between;row-gap:12px">{q}</div></div>'''
def b_tarot(t,a):
    return svg(1072,230,f'<rect width="1072" height="230" rx="24" fill="{NV}"/><rect x="12" y="12" width="1048" height="206" rx="18" fill="none" stroke="{GO}" stroke-width="6"/>'+"".join(_star(x,y,s,GO) for x,y,s in((60,54,14),(700,58,18),(640,186,12),(80,186,10),(1022,56,14),(1020,180,12)))+_sunrays(880,115,72,100,28,GO)+f'<circle cx="880" cy="115" r="72" fill="{IV}" stroke="{GO}" stroke-width="5"/><g transform="{place(880,115,.34)}">{outlined(a,"#b3202c",NV,5)}</g><text x="380" y="{115+size(t,96,620,.74)*.34:.0f}" text-anchor="middle" font-family="Cinzel Decorative" font-weight="900" font-size="{size(t,96,620,.74):.0f}" fill="{GO}">{t}</text>')

STYLES=["pixel","medieval","card","retro","zine","comic","desktop","journal","psych","blueprint","arcade","tarot"]
FAVORITES=["card","desktop"]                       # these two take two days out of three
OTHERS=[x for x in STYLES if x not in FAVORITES]   # the rest share the third day
def for_day(d):
    n=d.toordinal()-739981                          # counts from December 31, 2026
    return FAVORITES[n%3] if n%3<2 else OTHERS[(n//3)%len(OTHERS)]
LABEL=dict(pixel="Pixel art",medieval="Medieval",card="Trading card",retro="Retro",zine="Punk zine",comic="Comic book",desktop="Old desktop",journal="Field journal",psych="Psychedelic poster",blueprint="Blueprint",arcade="Arcade carpet",tarot="Tarot")
def front(style,c): return globals()[style](c)
def banner(style,t,a): return globals()["b_"+style](t,a)
