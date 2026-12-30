"""Pictures for each topic, drawn from scratch. Every picture fits a box about -50..390 wide and 0..260 tall.
Each function takes (fill, cut): the body colour and the colour of the lines that separate parts."""
import math, re

def _sty(fill): return f'fill="none" stroke="{fill}" stroke-linecap="round" stroke-linejoin="round"'
def _c(cx,cy,r): return f"M{cx-r:.1f},{cy:.1f} a{r},{r} 0 1 0 {2*r},0 a{r},{r} 0 1 0 {-2*r},0 Z"
def _rr(x,y,w,h,r): return f"M{x+r},{y} H{x+w-r} Q{x+w},{y} {x+w},{y+r} V{y+h-r} Q{x+w},{y+h} {x+w-r},{y+h} H{x+r} Q{x},{y+h} {x},{y+h-r} V{y+r} Q{x},{y} {x+r},{y} Z"
def _body(d,fill): return f'<path fill="{fill}" d="{d}"/>'
def _mark(d,cut): return f'<path class="cut" fill="{cut}" d="{d}"/>'
def _line(d,cut,w): return f'<path class="cut" fill="none" stroke="{cut}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" d="{d}"/>'

def raptor(fill,cut):
    st=_sty(fill)
    return f'''<path {st} stroke-width="17" d="M172,118 L186,166 L134,194"/><path {st} stroke-width="11" d="M134,194 L118,232 L144,240"/><path {st} stroke-width="7" d="M118,232 L136,248 M118,230 L108,218"/>
<path fill="{fill}" d="M2,80 L-46,62 L-34,78 L-58,82 L-36,91 L-54,106 L-26,103 L-32,120 L4,100 Z"/>
<path fill="{fill}" d="M0,80 C56,84 108,90 152,80 C184,66 220,70 244,68 C262,62 268,46 276,34 L264,30 L280,24 L272,14 L290,16 C300,6 320,4 338,12 C356,18 376,28 384,38 C388,45 384,51 376,51 L338,54 L366,62 C356,70 338,72 322,68 C312,76 308,92 302,106 C296,124 284,136 266,142 C244,152 212,154 184,146 C160,138 146,122 122,112 C84,102 40,100 0,100 Z"/>
<path fill="{fill}" stroke="{cut}" stroke-width="5" stroke-linejoin="round" d="M156,104 C160,84 206,82 216,112 C222,134 232,150 236,164 C224,178 204,174 192,162 C172,148 154,126 156,104 Z"/>
<path {st} stroke-width="17" d="M222,164 L190,204"/><path {st} stroke-width="11" d="M190,204 L208,240 L238,242"/><path {st} stroke-width="7" d="M208,240 L232,252 M206,232 L222,222 L228,230"/>
<path fill="{fill}" stroke="{cut}" stroke-width="5" stroke-linejoin="round" d="M246,92 C262,88 278,98 286,116 L312,140 L322,154 L308,150 L312,164 L298,154 C292,166 282,176 268,184 L270,172 C258,184 244,190 228,192 L236,178 C226,182 216,182 206,178 C226,166 238,150 242,132 C240,118 238,102 246,92 Z"/>'''+_mark(_c(326,30,6.5),cut)
def longneck(fill,cut):
    st=_sty(fill)
    return f'''<path {st} stroke-width="26" d="M128,170 L122,240 M232,168 L240,240"/>
<path fill="{fill}" d="M-48,196 C-10,190 40,150 84,122 C120,98 190,92 232,110 C262,104 280,74 292,44 C298,22 316,10 338,12 C356,14 372,24 378,34 C380,42 372,46 360,46 L328,48 C322,52 320,58 318,66 C308,106 292,146 262,170 C230,192 150,196 108,176 C60,168 10,196 -44,204 Z"/>
<path {st} stroke-width="28" d="M152,170 L156,244 M212,172 L206,244"/>'''+_line("M140,176 C138,200 140,220 141,246 M196,178 C194,200 192,226 191,246",cut,5)+_mark(_c(342,26,5),cut)+_line("M352,40 L372,38",cut,4)
def robot(fill,cut):
    return _body(_c(170,16,14),fill)+f'<path {_sty(fill)} stroke-width="10" d="M170,20 V60"/>'+_body(_rr(70,50,200,142,30),fill)+_body(_rr(38,94,24,56,10),fill)+_body(_rr(278,94,24,56,10),fill)+_body("M88,260 C88,216 124,204 170,204 C216,204 252,216 252,260 Z",fill)+_mark(_c(126,108,23),cut)+_mark(_c(214,108,23),cut)+_body(_c(132,102,8),fill)+_body(_c(220,102,8),fill)+_line("M120,160 H220 M145,152 V168 M170,152 V168 M195,152 V168",cut,7)+_line("M134,236 H206",cut,7)
def bubble(fill,cut):
    return _body("M30,14 H258 Q288,14 288,44 V142 Q288,172 258,172 H132 L78,222 L86,172 H30 Q0,172 0,142 V44 Q0,14 30,14 Z",fill)+_line("M42,60 H240 M42,94 H204 M42,128 H136",cut,13)+_body("M330,96 C336,136 344,144 384,150 C344,156 336,164 330,204 C324,164 316,156 276,150 C316,144 324,136 330,96 Z",fill)+_body("M256,188 C259,208 263,212 283,215 C263,218 259,222 256,242 C253,222 249,218 229,215 C249,212 253,208 256,188 Z",fill)
def heart(fill,cut):
    return _body("M170,254 C60,184 28,132 28,86 C28,36 66,8 104,8 C134,8 158,26 170,54 C182,26 206,8 236,8 C274,8 312,36 312,86 C312,132 280,184 170,254 Z",fill)+_line("M44,128 H112 L134,86 L164,178 L190,98 L206,128 H296",cut,13)
def dumbbell(fill,cut):
    return '<g transform="rotate(-16 170 130)">'+_body(_rr(-34,118,408,24,10),fill)+"".join(_body(_rr(x,y,w,h,12),fill) for x,y,w,h in((-8,70,34,120),(32,34,44,192),(264,34,44,192),(314,70,34,120)))+_line("M54,56 V204 M286,56 V204",cut,7)+_line("M120,122 V138 M138,122 V138 M156,122 V138 M174,122 V138 M192,122 V138 M210,122 V138",cut,5)+'</g>'
def ball(fill,cut):
    cx,cy,R=196,130,122; P=lambda r,a:(cx+r*math.cos(math.radians(a)),cy+r*math.sin(math.radians(a)))
    s=lambda pts:"M"+" L".join(f"{x:.1f},{y:.1f}" for x,y in pts)
    b=_body(_c(cx,cy,R),fill)+_mark(s([P(42,-90+72*k) for k in range(5)])+" Z",cut); seams=""
    for k in range(5):
        a=-90+72*k; seams+=s([P(42,a),P(80,a)])+" "+s([P(100,a+19),P(100,a+53)])+" "
        b+=_mark(s([P(78,a),P(100,a+19),P(R-1,a+15)])+f" A{R-1},{R-1} 0 0 0 "+"{:.1f},{:.1f}".format(*P(R-1,a-15))+" L{:.1f},{:.1f} Z".format(*P(100,a-19)),cut)
    return b+_line(seams,cut,6)+f'<path {_sty(fill)} stroke-width="11" d="M-40,70 H46 M-14,130 H50 M-40,190 H46"/>'
def rocket(fill,cut):
    return '<g transform="rotate(48 170 130)">'+_body("M170,-22 C216,20 226,92 214,168 H126 C114,92 124,20 170,-22 Z",fill)+_body("M118,108 C86,130 74,166 78,206 L122,178 Z M222,108 C254,130 266,166 262,206 L218,178 Z",fill)+_body("M140,182 H200 C202,220 184,232 170,274 C156,232 138,220 140,182 Z",fill)+_line("M130,174 H210",cut,8)+_mark(_c(170,76,24),cut)+_body(_c(170,76,12),fill)+_line("M170,200 V236",cut,7)+'</g>'
def whale(fill,cut):
    return _body("M30,160 C64,158 116,66 236,60 C338,56 392,112 388,164 C384,210 330,224 250,224 C150,224 64,206 30,160 Z",fill)+_body("M52,170 C14,150 2,118 6,86 C-20,98 -44,92 -50,70 C-36,42 2,44 22,66 C40,40 78,36 90,60 C86,84 64,92 44,86 C44,112 60,130 92,138 Z",fill)+_line("M128,184 C200,206 306,202 384,166",cut,6)+_line("M160,204 C180,212 210,216 230,217 M260,207 C280,211 300,213 318,212",cut,5)+_mark(_c(320,136,8),cut)+_body("M214,196 C210,226 190,248 160,256 C170,232 172,212 180,192 Z",fill)+_line("M214,198 C210,226 192,246 164,254",cut,5)+f'<path {_sty(fill)} stroke-width="10" d="M262,48 V22 C262,4 238,2 232,16 M262,22 C262,4 288,2 294,16"/>'
def octopus(fill,cut):
    st=_sty(fill)
    return f'<path {st} stroke-width="23" d="M112,140 C70,150 50,190 10,176 C-10,168 -8,146 8,144 M122,158 C96,190 80,232 40,232 C22,230 20,214 32,208 M150,164 C146,204 134,240 104,248 M228,140 C270,150 290,190 330,176 C350,168 348,146 332,144 M218,158 C244,190 260,232 300,232 C318,230 320,214 308,208 M190,164 C194,204 206,240 236,248"/>'+_body("M170,4 C230,4 262,48 254,100 C250,130 240,150 232,164 C200,178 140,178 108,164 C100,150 90,130 86,100 C78,48 110,4 170,4 Z",fill)+_mark(_c(140,116,15),cut)+_mark(_c(200,116,15),cut)+_body(_c(144,112,5),fill)+_body(_c(204,112,5),fill)+_line("M154,146 C164,154 176,154 186,146",cut,6)
def owl(fill,cut):
    return _body("M88,8 C112,24 140,28 170,28 C200,28 228,24 252,8 C262,44 268,80 268,130 C268,206 226,252 170,252 C114,252 72,206 72,130 C72,80 78,44 88,8 Z",fill)+_mark(_c(130,90,34),cut)+_mark(_c(210,90,34),cut)+_body(_c(130,90,24),fill)+_body(_c(210,90,24),fill)+_mark(_c(132,90,12),cut)+_mark(_c(208,90,12),cut)+_mark("M156,112 H184 L170,140 Z",cut)+_line("M112,166 q10,14 20,0 q10,14 20,0 q10,14 20,0 q10,14 20,0 q10,14 20,0 q8,14 16,0 M122,192 q10,14 20,0 q10,14 20,0 q10,14 20,0 q10,14 20,0 q8,12 16,0 M142,218 q10,13 19,0 q10,13 19,0 q9,13 18,0",cut,5)
def toucan(fill,cut):
    return _body("M112,58 C130,18 186,10 222,34 C300,18 376,46 386,104 C388,122 376,128 366,116 C336,92 286,96 242,104 C240,150 222,196 178,216 L112,258 L88,244 L104,206 C76,166 84,100 112,58 Z",fill)+_line("M224,40 C214,62 220,88 240,102",cut,8)+_line("M250,78 C290,64 334,68 366,96",cut,5)+_mark(_c(186,62,14),cut)+_body(_c(186,62,6),fill)+_line("M116,120 C120,164 140,186 168,198",cut,7)+f'<path {_sty(fill)} stroke-width="13" d="M20,224 H92 M200,224 H330"/>'
def book(fill,cut):
    return _body("M162,52 C124,24 62,18 -4,30 V218 C62,206 124,212 162,240 Z M178,52 C216,24 278,18 344,30 V218 C278,206 216,212 178,240 Z",fill)+_line("M26,72 C64,66 104,72 134,86 M26,112 C64,106 104,112 134,126 M26,152 C64,146 104,152 134,166 M314,72 C276,66 236,72 206,86 M314,112 C276,106 236,112 206,126 M314,152 C276,146 236,152 206,166",cut,8)
def gear(fill,cut):
    def g(cx,cy,R,r,n,h,off=0):
        p=[]
        for k in range(n):
            a=2*math.pi*k/n+off; w=math.pi/n
            for d,q in((-.62*w,r),(-.4*w,R),(.4*w,R),(.62*w,r)): p.append((cx+q*math.cos(a+d),cy+q*math.sin(a+d)))
        return "M"+" L".join(f"{x:.1f},{y:.1f}" for x,y in p)+" Z"
    return _body(g(112,146,112,86,11,36),fill)+_mark(_c(112,146,36),cut)+_body(_c(112,146,16),fill)+_body(g(286,78,78,58,9,22,.2),fill)+_mark(_c(286,78,24),cut)+_line("M112,86 V96 M112,196 V206 M52,146 H62 M162,146 H172",cut,8)
def coin(fill,cut):
    st="".join(_body(_rr(206,y,170,30,14),fill)+_line(f"M236,{y+9} V{y+21} M262,{y+9} V{y+21} M288,{y+9} V{y+21} M314,{y+9} V{y+21} M340,{y+9} V{y+21}",cut,5) for y in (218,182,146,110))
    return _body(_c(92,138,114),fill)+f'<path class="cut" fill="none" stroke="{cut}" stroke-width="7" d="{_c(92,138,92)}"/>'+_line("M126,102 C116,84 68,82 64,108 C62,136 124,132 124,164 C122,194 68,194 58,170 M92,68 V208",cut,13)+st
def magnet(fill,cut):
    return '<g transform="rotate(-24 170 130)">'+f'<path fill="{fill}" d="M62,20 H122 V136 C122,196 218,196 218,136 V20 H278 V140 C278,280 62,280 62,140 Z"/>'+_line("M62,72 H122 M218,72 H278",cut,9)+'</g>'+f'<path {_sty(fill)} stroke-width="11" d="M322,40 L350,22 M340,90 L374,90 M324,138 L352,156"/>'
def brain(fill,cut):
    return _body("M166,20 C150,-2 112,0 100,22 C70,18 48,44 58,70 C30,82 26,122 50,138 C40,168 64,198 94,194 C104,226 150,232 166,208 Z M174,20 C190,-2 228,0 240,22 C270,18 292,44 282,70 C310,82 314,122 290,138 C300,168 276,198 246,194 C236,226 190,232 174,208 Z",fill)+_line("M100,24 C104,44 122,52 138,46 M58,72 C76,66 96,78 98,96 M50,138 C72,146 100,138 110,120 M94,194 C90,174 108,160 128,166 M240,24 C236,44 218,52 202,46 M282,72 C264,66 244,78 242,96 M290,138 C268,146 240,138 230,120 M246,194 C250,174 232,160 212,166",cut,8)

def trike(fill,cut):
    st=_sty(fill)
    return f'<path {st} stroke-width="32" d="M112,176 L116,236 M222,164 L230,234"/>'+_body("M-50,176 C-14,150 16,116 60,92 C112,66 184,68 230,92 C250,102 258,116 258,132 C258,164 238,188 200,194 C150,202 88,200 48,188 C18,180 -12,184 -46,188 Z",fill)+f'<path {st} stroke-width="32" d="M66,172 L62,238 M184,176 L186,240"/>'+f'<path fill="{fill}" stroke="{cut}" stroke-width="5" stroke-linejoin="round" d="M230,134 C212,96 218,48 252,24 C278,36 294,58 296,82 C326,84 358,106 378,134 C388,148 376,154 360,154 C342,172 300,178 272,166 C250,160 238,150 230,134 Z"/>'+f'<path fill="{fill}" stroke="{cut}" stroke-width="5" stroke-linejoin="round" d="M282,90 C298,58 326,32 360,18 C350,50 330,78 306,100 Z"/>'+f'<path fill="{fill}" stroke="{cut}" stroke-width="5" stroke-linejoin="round" d="M340,108 C344,92 354,80 368,74 C368,92 368,108 360,122 Z"/>'+_mark(_c(304,120,7),cut)+_line("M318,156 C338,156 352,152 366,144 M262,52 C246,80 246,116 260,142 M84,186 V244 M206,190 V244",cut,5)
def gamepad(fill,cut):
    return _body("M66,46 H274 C334,46 370,118 378,184 C382,228 342,244 312,214 L268,172 H72 L28,214 C-2,244 -42,228 -38,184 C-30,118 6,46 66,46 Z",fill)+_line("M70,82 V134 M44,108 H96",cut,20)+"".join(_mark(_c(x,y,13),cut) for x,y in((266,80),(266,136),(238,108),(294,108)))+_line("M150,92 H190 M150,124 H190",cut,9)
def cards(fill,cut):
    c=lambda a,x: f'<g transform="rotate({a} 170 330) translate({x},0)"><path fill="{fill}" stroke="{cut}" stroke-width="6" d="{_rr(112,30,120,176,14)}"/>'
    dia=lambda cx,cy,r:_mark(f"M{cx},{cy-r} L{cx+r*.72:.0f},{cy} L{cx},{cy+r} L{cx-r*.72:.0f},{cy} Z",cut)
    return c(-26,0)+dia(140,62,15)+'</g>'+c(24,0)+dia(204,62,15)+'</g>'+c(-1,0)+_mark("M172,72 C190,98 214,108 214,130 C214,150 190,154 178,140 C178,154 182,160 190,166 H154 C162,160 166,154 166,140 C154,154 130,150 130,130 C130,108 154,98 172,72 Z",cut)+dia(134,52,11)+dia(210,184,11)+'</g>'
def bulb(fill,cut):
    return _body("M170,-4 C224,-4 262,34 262,84 C262,122 238,142 224,164 C218,174 216,184 216,192 H124 C124,184 122,174 116,164 C102,142 78,122 78,84 C78,34 116,-4 170,-4 Z",fill)+_body(_rr(124,200,92,20,8),fill)+_body(_rr(134,228,72,18,8),fill)+_line("M144,186 L136,104 L158,120 L170,100 L182,120 L204,104 L196,186",cut,8)+f'<path {_sty(fill)} stroke-width="11" d="M44,90 H10 M330,90 H296 M66,18 L42,-4 M274,18 L298,-4 M60,160 L34,176 M280,160 L306,176"/>'
def paw(fill,cut):
    e=lambda cx,cy,rx,ry,a:f'<g transform="rotate({a} {cx} {cy})">'+_body(f"M{cx-rx},{cy} a{rx},{ry} 0 1 0 {2*rx},0 a{rx},{ry} 0 1 0 {-2*rx},0 Z",fill)+'</g>'
    return e(78,100,27,40,-24)+e(136,50,29,44,-8)+e(206,50,29,44,8)+e(264,100,27,40,24)+_body("M171,112 C214,112 236,160 252,190 C268,222 244,254 212,246 C186,240 156,240 130,246 C98,254 74,222 90,190 C106,160 128,112 171,112 Z",fill)

ART=dict(trike=trike,gamepad=gamepad,cards=cards,bulb=bulb,paw=paw,raptor=raptor,longneck=longneck,robot=robot,bubble=bubble,heart=heart,dumbbell=dumbbell,ball=ball,rocket=rocket,whale=whale,octopus=octopus,owl=owl,toucan=toucan,book=book,gear=gear,coin=coin,magnet=magnet,brain=brain)
# three places on each picture where a label line can point
ANCHOR=dict(trike=[(346,30),(210,80),(120,150)],gamepad=[(280,56),(294,108),(300,190)],cards=[(230,60),(200,130),(230,190)],bulb=[(230,40),(196,110),(200,238)],paw=[(206,30),(264,100),(220,220)],raptor=[(326,26),(250,140),(214,236)],longneck=[(340,26),(200,120),(206,236)],robot=[(170,16),(214,108),(226,236)],bubble=[(200,60),(330,150),(256,215)],heart=[(236,40),(190,98),(236,196)],dumbbell=[(300,40),(180,130),(296,150)],ball=[(230,40),(196,130),(250,216)],rocket=[(270,30),(214,88),(120,190)],whale=[(290,14),(320,136),(300,206)],octopus=[(200,30),(200,116),(300,225)],owl=[(244,30),(210,90),(210,200)],toucan=[(330,60),(186,62),(150,180)],book=[(300,40),(270,112),(300,200)],gear=[(300,20),(286,78),(180,200)],coin=[(140,50),(100,138),(330,200)],magnet=[(236,20),(270,100),(200,216)],brain=[(236,30),(270,110),(230,196)])
TOPIC_ART=dict(ai="robot",using_ai="bubble",health="heart",muscle="dumbbell",soccer="ball",tech="rocket",animals="whale",dinosaurs="raptor",portuguese="toucan",games="gamepad",skill="bulb",fact="paw",how="gear",money="coin",persuasion="magnet",training="dumbbell",quiz="brain",learn="book")

def draw(name,fill,cut): return ART[name](fill,cut)
def halo(name,col,g):
    """the same shape grown by g on every side, for an outline"""
    t=re.sub(r'<path class="cut"[^>]*/>','',draw(name,col,col))
    t=re.sub(r'stroke-width="(\d+)"',lambda m:f'stroke-width="{int(m[1])+2*g}"',t)
    t=re.sub(r'<path fill="([^"]+)" d=',rf'<path fill="\1" stroke="\1" stroke-width="{2*g}" stroke-linejoin="round" d=',t)
    return t
def outlined(name,fill,line,g=4): return halo(name,line,g)+draw(name,fill,line)
