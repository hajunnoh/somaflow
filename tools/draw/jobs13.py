"""팔꿈치: 아픈 곳 찾기와 물통 내리기. 삐끗한 허리: 첫날부터 2주까지"""
from jobs7 import *
OUT,INN='#C9762C','#4F7F86'   # 바깥쪽(테니스엘보), 안쪽(골프엘보)
def lens(x,y,q,fn,i):   # 가까이서 본 그림을 담는 네모. fn은 480x480 안에 그린다
    s=q/480; r=f'x="{x:.0f}" y="{y:.0f}" width="{q:.0f}" height="{q:.0f}" rx="{30*s:.0f}"'
    return f'<clipPath id="ln{i}"><rect {r}/></clipPath><rect {r} fill="#FFFBF1"/><g clip-path="url(#ln{i})"><g transform="translate({x:.1f} {y:.1f}) scale({s:.4f})">{fn()}</g></g><rect {r} fill="none" stroke="#E3D3B4" stroke-width="4"/>'
def word(x,y,t,fs,c=INK,a='middle',w=700): return f'<text x="{x}" y="{y}" font-size="{fs}" font-weight="{w}" fill="{c}" text-anchor="{a}">{t}</text>'
def line(p,c,w): return '<path d="M'+'L'.join(f'{a},{b}' for a,b in p)+f'" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
def spot(x,y,c): return f'<circle cx="{x}" cy="{y}" r="31" fill="{c}" opacity=".22"/><circle cx="{x}" cy="{y}" r="16" fill="{c}" stroke="#FFFBF1" stroke-width="5"/>'
def where(lab=True):   # 손바닥을 앞으로 하고 내린 오른팔. 엄지 쪽이 바깥쪽
    C=LOOK['b']; o='<path d="M203,40C202,90 206,136 199,180C189,228 206,300 218,350L262,350C274,300 293,228 281,180C275,136 279,90 277,40Z" fill="'+SK1+'"/>'
    o+=f'<path d="M190,-10H290L284,78Q240,96 197,78Z" fill="{C["top"]}"/><path d="M197,78Q240,96 284,78" fill="none" stroke="{C["top2"]}" stroke-width="7"/>'
    o+=line([(214,372),(176,412),(170,428)],SK1,21)+f'<path d="M218,344C206,368 204,392 208,414H272C276,392 274,368 262,344Z" fill="{SK1}"/>'
    o+=''.join(line([p,q],SK1,15.5) for p,q in (((216,410),(212,450)),((232,412),(230,464)),((248,412),(249,462)),((264,408),(267,446))))
    o+=f'<path d="M220,182Q240,192 262,182" fill="none" stroke="{SK2}" stroke-width="6" stroke-linecap="round"/><path d="M226,356Q240,362 254,356" fill="none" stroke="{SK2}" stroke-width="5" stroke-linecap="round"/>'
    o+=spot(198,184,OUT)+spot(283,184,INN)
    if not lab: return o
    o+=word(152,172,'바깥쪽',36,OUT,'end',800)+word(152,212,'테니스엘보',28,INK,'end')+word(328,172,'안쪽',36,INN,'start',800)+word(328,212,'골프엘보',28,INK,'start')
    return o+word(148,436,'엄지',26,SOFT,'end',600)
def pour(up,fs=30):   # 탁자 끝에서 물통을 천천히 내린다. up: 손바닥이 위(골프엘보)
    C=LOOK['b']; ac=INN if up else OUT; W=(286,212); th,t0=(24,-30) if up else (28,-30)
    def fist(a):
        s='scale(1,-1)' if up else ''; o=f'<g transform="translate({W[0]} {W[1]}) rotate({a}) {s}">'
        o+=f'<path d="M-14,-22C16,-25 44,-27 64,-22Q84,-14 82,8L40,24L-14,21Z" fill="{SK1}"/>'+line([(68,0),(75,27),(52,42),(34,32)],SK1,24)+f'<path d="M61,11Q51,23 37,20" fill="none" stroke="{SK2}" stroke-width="5" stroke-linecap="round"/>'
        return o+line([(8,14),(30,27),(56,25)],SK2,17)+'</g>'
    r=rad(th); gx0,gy0=(54,-28 if up else 28); gx=W[0]+gx0*math.cos(r)-gy0*math.sin(r); gy=W[1]+gx0*math.sin(r)+gy0*math.cos(r); jt=gy+(84 if up else 54)
    o=f'<rect x="196" y="270" width="34" height="230" fill="{WOOD2}"/><rect x="-90" y="246" width="356" height="30" rx="8" fill="{WOOD}"/>'
    o+=f'<g opacity=".42">{fist(t0)}</g>'
    o+=f'<path d="M-90,170C60,162 190,182 290,189L290,234C200,244 90,248 -90,247Z" fill="{SK1}"/><path d="M-90,164C20,160 84,164 122,168Q134,208 122,248H-90Z" fill="{C["top"]}"/><path d="M122,168Q134,208 122,248" fill="none" stroke="{C["top2"]}" stroke-width="7"/>'
    o+=f'<clipPath id="jg{int(up)}"><rect x="{gx-54:.1f}" y="{jt:.1f}" width="108" height="122" rx="20"/></clipPath><rect x="{gx-54:.1f}" y="{jt:.1f}" width="108" height="122" rx="20" fill="#E4F1F4"/><rect x="{gx-54:.1f}" y="{jt+42:.1f}" width="108" height="90" fill="#9CCBDA" clip-path="url(#jg{int(up)})"/><rect x="{gx-54:.1f}" y="{jt:.1f}" width="108" height="122" rx="20" fill="none" stroke="#5C8794" stroke-width="6"/>'
    o+=fist(th)+f'<path d="M{gx-36:.1f},{jt:.1f}C{gx-36:.1f},{gy+22:.1f} {gx-16:.1f},{gy:.1f} {gx:.1f},{gy:.1f}C{gx+16:.1f},{gy:.1f} {gx+36:.1f},{gy+22:.1f} {gx+36:.1f},{jt:.1f}" fill="none" stroke="#5C8794" stroke-width="10" stroke-linecap="round"/>'
    p=lambda a,q:(W[0]+math.cos(rad(a))*q,W[1]+math.sin(rad(a))*q)
    o+=line([(250,132),(292,180)],SOFT,3.5)+word(238-(fs-30),126,'손바닥' if up else '손등',fs,INK,'middle')
    return '<g transform="translate(-52 6)">'+o+arc([p(-30,128),p(-2,150),p(26,128)],1.25,ac)+word(470,226,'3초',40,ac,'middle',800)+'</g>'
def elbow(P):
    W,H,_=lay(P); S=CFG['share']; F=[where,lambda:pour(False),lambda:pour(True)]; T=[('먼저','아픈 자리 찾기'),('바깥쪽이 아프면','손등을 위로'),('안쪽이 아프면','손바닥을 위로')]; b=''
    if P:   # 휴대폰: 팔 그림은 넓게 위에, 물통 그림 둘은 아래에 나란히
        r='x="24" y="24" width="952" height="520" rx="30"'; z=1.06; x0=500-240*z
        b=f'<clipPath id="lnA"><rect {r}/></clipPath><rect {r} fill="#FFFBF1"/><g clip-path="url(#lnA)"><g transform="translate({x0:.1f} 26) scale({z})">{where(False)}</g></g><rect {r} fill="none" stroke="#E3D3B4" stroke-width="4"/>'
        b+=word(396,206,'바깥쪽',56,OUT,'end',800)+word(396,266,'테니스엘보',47,INK,'end')+word(606,206,'안쪽',56,INN,'start',800)+word(606,266,'골프엘보',47,INK,'start')+word(404,486,'엄지',38,SOFT,'end',600)
        for k in (0,1): x=24+486*k; t=T[k+1]; w=cardw(*t,(36,45)); b+=lens(x,566,466,lambda:pour(bool(k),44),k+1)+card(round(x+233-w/2),1052,w,*t,fs=(36,45))
        return b,{}
    q,y=(330,330) if S else (486,120)
    for i,f in enumerate(F): cx=280+520*i; w=cardw(*T[i],(29,40)); b+=lens(cx-q/2,y,q,f,i)+card(round(cx-w/2),y+q+(22 if S else 34),w,*T[i],fs=(29,40))
    return b,{}
def calfup(x,g,k,look='d'):   # x: 엉덩이. 누워서 종아리를 의자에 올리고 쉰다
    s,J=man(x,g,k,hip=(0,Y(30)),near=(164,91),far=(160,90),torso=-90,head=-86,arm=(84,92),look=look,pitch=-84,pitch2=-84)
    return quilt(x-318*k,x+40*k,g,k)+chair(x+62*k,g,k,flip=True,h=146,d=150)+f'<rect x="{x-296*k:.0f}" y="{g-13*k:.0f}" width="{100*k:.0f}" height="{17*k:.0f}" rx="{8*k:.0f}" fill="#FFFDF6"/>'+s
def hourly(x,g,k,look='d'):   # 한 시간에 한 번 일어나 집 안을 걷는다
    cx,cy,r=x+176*k,g-560*k,62*k; h=lambda a,q,w:f'<path d="M{cx:.0f},{cy:.0f}L{cx+math.sin(rad(a))*r*q:.0f},{cy-math.cos(rad(a))*r*q:.0f}" stroke="{INK}" stroke-width="{w*k:.1f}" stroke-linecap="round"/>'
    return f'<circle cx="{cx:.0f}" cy="{cy:.0f}" r="{r:.0f}" fill="#FFFEF9" stroke="{WOOD}" stroke-width="{11*k:.0f}"/>'+h(0,.66,8)+h(90,.46,10)+walker(x,g,k,look)
def sprain(P): return trio(P,[(calfup,-52,.84,.92,'R',34),(hourly,40,.80,.535,'R',120),(L_(hinge,'d'),20,.84,.62,'R',120)],[('첫날','종아리 올리고 쉬기'),('한 시간에 한 번','일어나 집 안 걷기'),('2주 무렵','엉덩이로 숙이기')],win=(120,120,360,210))
JOBS={'elbow':(elbow,['테니스엘보 운동,','물통을 천천히 내리세요']),'sprain':(sprain,['허리 삐끗했을 때,','첫 사흘과 그다음 2주'])}
