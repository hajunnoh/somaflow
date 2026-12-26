"""옆에서 본 사람. 마디 길이는 키 600을 기준으로 한 인체 비율로 고정하고 각도만 바꾼다.
각도는 바닥 기준. 다리와 팔: 곧게 아래 0, 앞쪽 +, 뒤쪽 -. 몸통: 곧게 위 0, 앞으로 숙이면 +
국소 좌표: 가까운 발목이 (0,0), 아래가 +, 바닥은 y=27"""
import math
from jobs5 import *
TH,SK,TO,UA,FA=147,147,174,112,96
SK1,SK2='#E2B892','#CFA27C'
LOOK={'a':dict(top='#7E9F70',top2='#67875B',leg='#6B6259',leg2='#544C45',hair='#5E5148',shoe='#A8552F',shoe2='#8A4626',bun=True),
      'b':dict(top='#6E8C8C',top2='#587474',leg='#6B6259',leg2='#544C45',hair='#4E463F',shoe='#A8552F',shoe2='#8A4626',bun=False),
      'c':dict(top='#B9785A',top2='#9C6147',leg='#6B6259',leg2='#544C45',hair='#BDB7AE',shoe='#6E5A48',shoe2='#57473A',bun=True),
      'd':dict(top='#D08A3E',top2='#B2722C',leg='#5B6B60',leg2='#47564C',hair='#4E463F',shoe='#A8552F',shoe2='#8A4626',bun=False),
      'e':dict(top='#7F9670',top2='#687F5A',leg='#6B6259',leg2='#544C45',hair='#BDB7AE',shoe='#6E5A48',shoe2='#57473A',bun=False)}
rad=math.radians
def dn(p,a,L): return (p[0]+math.sin(rad(a))*L,p[1]+math.cos(rad(a))*L)
def up(p,a,L): return (p[0]+math.sin(rad(a))*L,p[1]-math.cos(rad(a))*L)
def ik(a,t,L1,L2,side):
    """a에서 t까지 두 마디로 잇는 각도. side: 가운데 마디(팔꿈치, 무릎)가 나오는 쪽 +1/-1"""
    dx,dy=t[0]-a[0],t[1]-a[1]; d=min(math.hypot(dx,dy),L1+L2-.5); base=math.degrees(math.atan2(dx,dy)); c=(L1*L1+d*d-L2*L2)/(2*L1*d); a1=base+side*math.degrees(math.acos(max(-1,min(1,c))))
    m=dn(a,a1,L1); return a1,math.degrees(math.atan2(t[0]-m[0],t[1]-m[1]))
def toe_drop(p): return 43*math.sin(rad(p))+14*math.cos(rad(p))+13   # 발목에서 앞꿈치 바닥까지의 높이
def man(x,g,k,near=(0,0),far=None,torso=0,arm=(0,0),arm2=None,hip=None,look='a',head=None,pitch=0,pitch2=None,hold='',hold2='',flip=False,grab=None,grab2=None,elbow=-1,tip=0,shoe=True,shp=None,spine=None,nearp=None,farp=None,elbow2=None,glove=None,hat=None,pack=None):
    """near/far=(허벅지, 정강이) 각도, pitch: 뒤꿈치를 든 각도, tip: 앞꿈치로 선 각도(바닥 높이를 스스로 맞춘다)
    grab: 손이 닿을 곳(그림 좌표), hip: 엉덩이 자리(국소 좌표). 돌려주는 값은 (그림, 관절의 그림 좌표)"""
    C=LOOK[look]; far=far or near
    if tip: pitch=tip; pitch2=tip if pitch2 is None else pitch2; g=g-(toe_drop(tip)-27)*k
    if pitch2 is None: pitch2=0
    sgn=-1 if flip else 1; X=lambda p:(x+sgn*p[0]*k,g+(p[1]-27)*k); inv=lambda q:((q[0]-x)*sgn/k,(q[1]-g)/k+27); T=lambda p:'{:.1f},{:.1f}'.format(*X(p))
    if hip is None:
        kn=(-math.sin(rad(near[1]))*SK,-math.cos(rad(near[1]))*SK); hp=(kn[0]-math.sin(rad(near[0]))*TH,kn[1]-math.cos(rad(near[0]))*TH)
    else: hp=hip
    leg=lambda a:(dn(hp,a[0],TH),dn(dn(hp,a[0],TH),a[1],SK))
    kn,an=nearp or leg(near); kn2,an2=farp or leg(far); sh=shp or up(hp,torso,TO); ht=torso*.72 if head is None else head; hd=up(sh,ht,68)
    if grab: arm=ik(sh,inv(grab),UA,FA,elbow)
    arm2=arm2 or arm
    if grab2: arm2=ik(sh,inv(grab2),UA,FA,elbow if elbow2 is None else elbow2)
    el=dn(sh,arm[0],UA); ha=dn(el,arm[1],FA); el2=dn(sh,arm2[0],UA); ha2=dn(el2,arm2[1],FA)
    def limb(ps,c,w): return f'<path d="M'+'L'.join(T(p) for p in ps)+f'" fill="none" stroke="{c}" stroke-width="{w*k:.1f}" stroke-linecap="round" stroke-linejoin="round"/>'
    def foot(a,pt,c):
        r=rad(pt); f=lambda u,v:(a[0]+u*math.cos(r)-v*math.sin(r),a[1]+u*math.sin(r)+v*math.cos(r)); return limb([f(-11,14),f(43,14)],c,26)
    def hand(p,c): cx,cy=X(p); return f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{13*k:.1f}" fill="{c}"/>'
    def armd(a,b,c,sk,t): return limb([b,c],sk,20)+limb([a,b,(b[0]*.3+c[0]*.7,b[1]*.3+c[1]*.7)],t,26)+hand(c,glove or sk)
    def bagd():
        L_=math.hypot(sh[0]-hp[0],sh[1]-hp[1]); u=((sh[0]-hp[0])/L_,(sh[1]-hp[1])/L_); n=(u[1],-u[0]); f=lambda a,b:T((hp[0]+u[0]*a+n[0]*b,hp[1]+u[1]*a+n[1]*b))
        return f'<path d="M{f(34,24)}L{f(168,24)}L{f(160,74)}L{f(40,82)}Z" fill="{pack}" stroke="{pack}" stroke-width="{22*k:.1f}" stroke-linejoin="round"/><path d="M{f(48,92)}L{f(92,90)}" stroke="#00000022" stroke-width="{9*k:.1f}" stroke-linecap="round"/>'
    def strap():
        L_=math.hypot(sh[0]-hp[0],sh[1]-hp[1]); u=((sh[0]-hp[0])/L_,(sh[1]-hp[1])/L_); n=(u[1],-u[0]); f=lambda a,b:T((hp[0]+u[0]*a+n[0]*b,hp[1]+u[1]*a+n[1]*b))
        return f'<path d="M{f(190,18)}C{f(196,-22)} {f(150,-30)} {f(78,24)}" fill="none" stroke="{pack}" stroke-width="{12*k:.1f}" stroke-linecap="round"/>'
    o=armd(sh,el2,ha2,SK2,C['top2'])+hold2+(bagd() if pack else '')+foot(an2,pitch2,C['shoe2'])+limb([hp,kn2,an2],C['leg2'],38)
    nk=(sh[0]*.42+hd[0]*.58,sh[1]*.42+hd[1]*.58); o+=limb([sh,nk],SK1,24)+(limb([hp,sh],C['top'],56) if not spine else f'<path d="M{T(hp)}Q{T(spine)} {T(sh)}" fill="none" stroke="{C["top"]}" stroke-width="{56*k:.1f}" stroke-linecap="round"/>')
    hx,hy=X(hd); t=ht*sgn; b=f'<circle cx="{hx-sgn*40*k:.1f}" cy="{hy-12*k:.1f}" r="{13*k:.1f}" fill="{C["hair"]}"/>' if C['bun'] else ''
    o+=f'<g transform="rotate({t:.0f} {hx:.1f} {hy:.1f})">{b}<circle cx="{hx-sgn*4*k:.1f}" cy="{hy-4*k:.1f}" r="{35*k:.1f}" fill="{C["hair"]}"/><circle cx="{hx+sgn*7*k:.1f}" cy="{hy+6*k:.1f}" r="{29*k:.1f}" fill="{SK1}"/>'+(f'<path d="M{hx-sgn*41*k:.1f},{hy-6*k:.1f}C{hx-sgn*42*k:.1f},{hy-58*k:.1f} {hx+sgn*34*k:.1f},{hy-60*k:.1f} {hx+sgn*34*k:.1f},{hy-12*k:.1f}Z" fill="{hat}"/><path d="M{hx-sgn*39*k:.1f},{hy-7*k:.1f}L{hx+sgn*34*k:.1f},{hy-13*k:.1f}" stroke="#F6E9D2" stroke-width="{14*k:.1f}" stroke-linecap="round"/><circle cx="{hx-sgn*4*k:.1f}" cy="{hy-56*k:.1f}" r="{12*k:.1f}" fill="{hat}"/>' if hat else '')+'</g>'
    if hat: o+=limb([(sh[0]*.70+nk[0]*.30-8,sh[1]*.70+nk[1]*.30),(sh[0]*.30+nk[0]*.70+10,sh[1]*.30+nk[1]*.70)],hat,30)
    if pack: o+=strap()
    o+=foot(an,pitch,C['shoe'])+limb([hp,kn,an],C['leg'],41)+limb([hp,up(hp,torso,20) if not spine else (hp[0]+(spine[0]-hp[0])*.16,hp[1]+(spine[1]-hp[1])*.16)],C['leg'],57)+hold+armd(sh,el,ha,SK1,C['top2'])
    return o,{n:X(p) for n,p in dict(hip=hp,sh=sh,hd=hd,kn=kn,an=an,ha=ha,el=el,kn2=kn2,an2=an2,ha2=ha2).items()}
WOOD,WOOD2='#B98A57','#97693C'
CH,CB=165,350   # 의자: 앉는 판 높이, 등받이 높이
def chair(x,g,k,flip=False,h=CH,d=138):   # x: 앉는 판의 앞쪽 끝
    s=-1 if flip else 1; q=lambda a,b:f'{x-s*a*k:.1f},{g-b*k:.1f}'; w=lambda t:f'{t*k:.1f}'
    return (f'<path d="M{q(16,h-8)}L{q(12,6)}M{q(d-12,h-8)}L{q(d+4,6)}" stroke="{WOOD2}" stroke-width="{w(15)}" stroke-linecap="round"/><path d="M{q(d-6,h)}L{q(d+18,CB)}" stroke="{WOOD2}" stroke-width="{w(16)}" stroke-linecap="round"/>'
            f'<path d="M{q(4,h)}L{q(d,h)}" stroke="{WOOD}" stroke-width="{w(20)}" stroke-linecap="round"/><path d="M{q(d+9,CB-70)}L{q(d+18,CB)}" stroke="{WOOD}" stroke-width="{w(26)}" stroke-linecap="round"/>')
def bell(x,y,k,s=1):   # 케틀벨: (x,y)는 손잡이 가운데
    r=40*k*s; return f'<path d="M{x-r*.62:.1f},{y+r*.75:.1f}C{x-r*.80:.1f},{y-r*.18:.1f} {x+r*.80:.1f},{y-r*.18:.1f} {x+r*.62:.1f},{y+r*.75:.1f}" fill="none" stroke="#4A4541" stroke-width="{r*.28:.1f}" stroke-linecap="round"/><circle cx="{x:.1f}" cy="{y+r*1.32:.1f}" r="{r*.86:.1f}" fill="#4A4541"/><circle cx="{x-r*.24:.1f}" cy="{y+r*1.08:.1f}" r="{r*.20:.1f}" fill="#7A736C"/>'
def wall(x,g,h,w=26,c='#D9C7A6'): return f'<rect x="{x:.0f}" y="{g-h:.0f}" width="{w:.0f}" height="{h:.0f}" rx="{w*.18:.0f}" fill="{c}"/>'
def dots(a,b,k,c=LINE): return f'<path d="M{a[0]:.0f},{a[1]:.0f}L{b[0]:.0f},{b[1]:.0f}" stroke="{c}" stroke-width="{7*k:.1f}" stroke-linecap="round" stroke-dasharray="{1*k:.1f} {17*k:.1f}"/>'
def arc(p,k,c=LINE):   # 화살표가 달린 굽은 선. p: 점 셋
    (x0,y0),(x1,y1),(x2,y2)=p; a=math.atan2(y2-y1,x2-x1); L=22*k; h=''.join(f'M{x2:.1f},{y2:.1f}L{x2-L*math.cos(a+d):.1f},{y2-L*math.sin(a+d):.1f}' for d in (.6,-.6))
    return f'<path d="M{x0:.1f},{y0:.1f}Q{x1:.1f},{y1:.1f} {x2:.1f},{y2:.1f}{h}" fill="none" stroke="{c}" stroke-width="{9*k:.1f}" stroke-linecap="round" stroke-linejoin="round"/>'
def ghost(s,o=.30): return f'<g opacity="{o}">{s}</g>'
def matt(x0,x1,g,k,c='#C9A7A0'): return f'<rect x="{x0:.0f}" y="{g-5*k:.0f}" width="{x1-x0:.0f}" height="{12*k:.0f}" rx="{5*k:.0f}" fill="{c}"/>'
# ---- 동작. (x: 가까운 발목, g: 바닥, k: 크기)
def sit_stand(x,g,k,look='a',cross=False):
    b,J=man(x,g,k,near=(66,-14),torso=38,arm=(12,152) if cross else (30,104),look=look); hx,hy=J['hip']
    return chair(x-34*k,g,k)+b+arc([(hx-64*k,hy-104*k),(hx-70*k,hy-190*k),(hx-20*k,hy-250*k)],k)
def heel_raise(x,g,k,look='a',support=True):
    cx=x+296*k; back=(cx-(138+18)*k,g-(CB+15)*k)
    b,J=man(x,g,k,near=(1,1),torso=1,look=look,tip=36,**(dict(grab=back,grab2=back) if support else dict(arm=(10,40))))
    return (chair(cx,g,k) if support else '')+b+arc([(x-62*k,g-8*k),(x-74*k,g-56*k),(x-60*k,g-106*k)],k)
def one_leg(x,g,k,look='a',h=470):
    sh=(x,g-(27+TH+SK+TO)*k); t=(x+176*k,sh[1]+20*k)
    b,J=man(x,g,k,far=(40,-26),torso=0,arm=(4,10),grab2=t,look=look); return wall(t[0]+12*k,g,h*k,26*k)+b
def wall_squat(x,g,k,look='b',h=500):
    s,J=man(x,g,k,near=(62,0),torso=0,grab=None,arm=(16,40),look=look); w=26*k; return wall(J['hip'][0]-29*k-w,g,h*k,w)+s
def squat(x,g,k,look='b',box=False,bellk=False):
    a=dict(near=(80,-24),torso=40,look=look)
    if bellk: _,J=man(x,g,k,arm=(24,146),**a); s,J=man(x,g,k,arm=(24,146),hold=bell(J['ha'][0]+3*k,J['ha'][1]-1*k,k),**a)
    else: s,J=man(x,g,k,arm=(82,92),**a)
    if box: hx,hy=J['hip']; t=hy+31*k; s=f'<rect x="{hx-78*k:.0f}" y="{t:.0f}" width="{128*k:.0f}" height="{g-t:.0f}" rx="{6*k:.0f}" fill="{WOOD}"/><path d="M{hx-78*k:.0f},{t+34*k:.0f}h{128*k:.0f}" stroke="{WOOD2}" stroke-width="{5*k:.0f}"/>'+s
    return s
def hinge(x,g,k,look='b',line=True):
    s,J=man(x,g,k,near=(34,-9),torso=62,arm=(2,10),look=look)
    if line: s+=dots((J['hip'][0]-30*k,J['hip'][1]-46*k),(J['sh'][0]-26*k,J['sh'][1]-44*k),k)
    return s+arc([(J['hip'][0]-46*k,J['hip'][1]-26*k),(J['hip'][0]-86*k,J['hip'][1]-10*k),(J['hip'][0]-116*k,J['hip'][1]+22*k)],k) if False else s
def deadlift(x,g,k,look='b'):
    a=dict(near=(52,-13),torso=60,arm=(0,4),look=look); _,J=man(x,g,k,**a); s,_=man(x,g,k,**a); return bell(J['ha2'][0]+2*k,J['ha2'][1]-2*k,k*1.12,1)+s
def bird_dog(x,g,k,look='b'):   # x: 무릎. 가까운 쪽 무릎과 먼 쪽 손으로 버티고, 반대쪽을 뻗는다
    hp=(0,27-22-TH); s,J=man(x,g,k,hip=hp,near=(0,-86),far=(-83,-83),torso=72.6,arm=(96,96),arm2=(0,0),head=66,look=look,pitch=164,pitch2=64)
    return matt(J['an'][0]-60*k,J['ha2'][0]+60*k,g,k)+s
def plank(x,g,k,look='b'):   # x: 발목
    p=80; ah=toe_drop(p); sh=UA+12; a=math.degrees(math.asin((sh-ah)/(TH+SK+TO))); hp=((TH+SK)*math.cos(rad(a)),27-ah-(TH+SK)*math.sin(rad(a)))
    s,J=man(x,g,k,hip=hp,near=(a-90,a-90),torso=90-a,arm=(0,90),head=78,look=look,pitch=p,pitch2=p); return matt(x-50*k,J['ha'][0]+50*k,g,k)+s
def split_squat(x,g,k,look='b'):   # x: 앞발 발목
    s,_=man(x,g,k,near=(80,-2),far=(-15,-90),torso=5,arm=(8,16),look=look,pitch2=78); return s
def heel_one(x,g,k,look='b'):
    s,_=man(x,g,k,near=(1,1),far=(14,-46),torso=1,arm=(14,34),look=look,tip=36,pitch2=10); return s+arc([(x-62*k,g-8*k),(x-74*k,g-56*k),(x-60*k,g-106*k)],k)
def runner(x,g,k,look='b',flip=False): return man(x,g,k,near=(-20,-44),far=(62,-24),torso=11,arm=(44,134),arm2=(-50,42),look=look,tip=30,pitch2=-6,flip=flip)[0]
def walker(x,g,k,look='b',flip=False): return man(x,g,k,near=(20,8),far=(-14,-30),torso=5,arm=(-24,-8),arm2=(26,48),look=look,pitch2=34,flip=flip)[0]
def sway(x,g,k,look='b'):   # 앞으로 숙이고 뒤로 젖혀 보며 편한 쪽 찾기
    a,_=man(x,g,k,torso=40,arm=(6,12),look=look); c,_=man(x,g,k,torso=-20,arm=(-6,4),look=look,head=-26); s,J=man(x,g,k,torso=0,arm=(-34,62),look=look); y=J['hd'][1]-70*k
    return ghost(a)+ghost(c)+s

def calf(x,g,k,look='c'):   # 의자에 앉아 종아리 둘레를 재는 모습
    h=150; hp=(-TH*math.sin(rad(88)),27-27-SK+TH*0-math.cos(rad(88))*TH); b,J=man(x,g,k,near=(88,0),torso=24,look=look,arm=(0,0)); an,kn=J['an'],J['kn']; q=(kn[0]*.62+an[0]*.38,kn[1]*.62+an[1]*.38)
    b,J=man(x,g,k,near=(88,0),torso=30,look=look,grab=(q[0]+14*k,q[1]-6*k),grab2=(q[0]+30*k,q[1]-2*k),elbow=1)
    t=(f'<rect x="{q[0]-25*k:.1f}" y="{q[1]-7*k:.1f}" width="{50*k:.1f}" height="{15*k:.1f}" rx="{4*k:.1f}" fill="#F3C34A" stroke="{LINE}" stroke-width="{3*k:.1f}"/>'+''.join(f'<path d="M{q[0]+a*k:.1f},{q[1]-6*k:.1f}v{7*k:.1f}" stroke="#7A4A14" stroke-width="{2.4*k:.1f}"/>' for a in (-16,-8,0,8,16))
       +f'<path d="M{q[0]+24*k:.1f},{q[1]+1*k:.1f}C{q[0]+58*k:.1f},{q[1]+6*k:.1f} {q[0]+50*k:.1f},{q[1]+48*k:.1f} {q[0]+78*k:.1f},{q[1]+58*k:.1f}" fill="none" stroke="#F3C34A" stroke-width="{12*k:.1f}" stroke-linecap="round"/>')
    return chair(x-34*k,g,k,h=h)+b+t,q
def watch(x,y,r,sec,fs=None):   # 초시계
    a=rad(sec*6); P=lambda t,q:(x+math.sin(t)*r*q,y-math.cos(t)*r*q); e=P(a,.86); big=1 if sec>30 else 0
    return (f'<rect x="{x-r*.16:.1f}" y="{y-r*1.34:.1f}" width="{r*.32:.1f}" height="{r*.3:.1f}" rx="{r*.06:.1f}" fill="#4A4541"/><circle cx="{x}" cy="{y}" r="{r}" fill="{CREAM}" stroke="#4A4541" stroke-width="{r*.12:.1f}"/>'
            f'<path d="M{x},{y}L{x},{y-r*.86:.1f}A{r*.86:.1f},{r*.86:.1f} 0 {big} 1 {e[0]:.1f},{e[1]:.1f}Z" fill="#F0B27A"/>'+''.join(f'<path d="M{P(rad(q*30),.80)[0]:.1f},{P(rad(q*30),.80)[1]:.1f}L{P(rad(q*30),.9)[0]:.1f},{P(rad(q*30),.9)[1]:.1f}" stroke="#4A4541" stroke-width="{r*.05:.1f}"/>' for q in range(12))
            +f'<path d="M{x},{y}L{e[0]:.1f},{e[1]:.1f}" stroke="{LINE}" stroke-width="{r*.09:.1f}" stroke-linecap="round"/><circle cx="{x}" cy="{y}" r="{r*.09:.1f}" fill="#4A4541"/>')

# ---- 누운 자세와 도구. 높이는 바닥에서 잰 값(위가 +)으로 적고 Y()로 바꾼다
Y=lambda h:27-h
def quilt(x0,x1,g,k,c='#E9E0EC',e='#CDBFD3'): return f'<rect x="{x0:.0f}" y="{g-3*k:.0f}" width="{x1-x0:.0f}" height="{22*k:.0f}" rx="{10*k:.0f}" fill="{c}"/><path d="M{x0+14*k:.0f},{g+12*k:.0f}H{x1-14*k:.0f}" stroke="{e}" stroke-width="{4*k:.1f}" stroke-linecap="round"/>'
def prone(x,g,k,look='b'):   # x: 엉덩이. 엎드려 팔꿈치를 대고 가슴을 살짝 세운다
    s,J=man(x,g,k,hip=(0,Y(30)),near=(-90,-90),far=(-90,-90),shp=(158,Y(112)),spine=(92,Y(26)),head=26,arm=(6,88),torso=60,look=look,pitch=168,pitch2=168); return quilt(x-345*k,x+290*k,g,k)+s
def supine(x,g,k,look='b',both=False):   # x: 엉덩이. 누워서 무릎을 가슴 쪽으로 당긴다
    kw=dict(hip=(0,Y(32)),torso=-90,head=-83,look=look,near=(214,84)); far=(207,78) if both else (90,90); _,J=man(x,g,k,far=far,**kw); q=(J['kn'][0]+26*k,J['kn'][1]+4*k)
    s,J=man(x,g,k,far=far,grab=q,grab2=(q[0]+6*k,q[1]-4*k),elbow=1,pitch=-6,pitch2=-10 if both else -90,**kw); x0=x-300*k; return quilt(x0-10*k,x+(200 if both else 330)*k,g,k)+f'<rect x="{x-292*k:.0f}" y="{g-14*k:.0f}" width="{96*k:.0f}" height="{18*k:.0f}" rx="{8*k:.0f}" fill="#FFFDF6"/>'+s
def bridge(x,g,k,look='b'):   # x: 발목. 엉덩이를 들어 어깨에서 무릎까지 곧게
    a=man(x,g,k,near=(116,-2),torso=-116,head=-90,arm=(84,90),look=look); hx,hy=a[1]['hip']; return matt(x-360*k,x+80*k,g,k)+a[0]+arc([(hx-6*k,g-14*k),(hx-10*k,hy+60*k),(hx-4*k,hy+40*k)],k)
def side(x,g,k,look='a',mode='raise'):   # x: 엉덩이. 옆으로 누운 사람을 앞에서 본 모습, 머리는 왼쪽
    C=LOOK[look]; T=lambda a,h:f'{x+a*k:.1f},{g-h*k:.1f}'
    L=lambda ps,c,w:f'<path d="M'+'L'.join(T(*q) for q in ps)+f'" fill="none" stroke="{c}" stroke-width="{w*k:.1f}" stroke-linecap="round" stroke-linejoin="round"/>'
    o=(quilt(x-330*k,x+300*k,g,k) if mode!='raise' else matt(x-350*k,x+300*k,g,k))
    if mode=='raise': o+=L([(-172,24),(-262,14),(-330,14)],SK2,20)+L([(-172,24),(-236,17)],C['top2'],26)
    else: o+=f'<rect x="{x-318*k:.0f}" y="{g-40*k:.0f}" width="{128*k:.0f}" height="{40*k:.0f}" rx="{17*k:.0f}" fill="#FFFDF6"/>'
    ph=62 if mode!='raise' else 58
    lo=[(0,26),(104,24),(206,22)]; o+=L([(206,22),(214,34)],C['shoe2'],25)+L(lo,C['leg2'],39)
    if mode!='raise': o+=f'<rect x="{x+52*k:.0f}" y="{g-84*k:.0f}" width="{150*k:.0f}" height="{46*k:.0f}" rx="{20*k:.0f}" fill="#F3D9A4"/>'; hi=[(0,82),(104,104),(208,98)]; ft=[(208,98),(217,110)]
    else: hi=[(0,82),(127,152),(256,223)]; ft=[(256,223),(259,244)]
    o+=L([(-184,62),(-214,62)],SK1,26)
    o+=f'<circle cx="{x-250*k:.1f}" cy="{g-ph*k:.1f}" r="{35*k:.1f}" fill="{C["hair"]}"/>'+(f'<circle cx="{x-290*k:.1f}" cy="{g-(ph+4)*k:.1f}" r="{13*k:.1f}" fill="{C["hair"]}"/>' if C['bun'] else '')+f'<circle cx="{x-240*k:.1f}" cy="{g-ph*k:.1f}" r="{29*k:.1f}" fill="{SK1}"/>'
    o+=f'<path d="M{T(-180,8)}Q{T(-206,62)} {T(-180,116)}Q{T(-164,122)} {T(-140,112)}Q{T(-84,90)} {T(-20,104)}L{T(-14,4)}Q{T(-90,20)} {T(-150,4)}Z" fill="{C["top"]}"/>'
    o+=L(ft,C['shoe'],25)+f'<path d="M{T(-36,102)}Q{T(24,112)} {T(26,72)}L{T(26,30)}Q{T(18,2)} {T(-32,5)}Z" fill="{C["leg"]}"/>'+L(hi,C['leg'],41)
    o+=L([(-164,98),(-120,58),(-104,18)],SK1,20)+L([(-164,98),(-120,58),(-112,38)],C['top2'],26)+f'<circle cx="{x-103*k:.1f}" cy="{g-16*k:.1f}" r="{13*k:.1f}" fill="{SK1}"/>'
    if mode=='raise': o+=arc([(x+288*k,g-92*k),(x+318*k,g-150*k),(x+300*k,g-208*k)],k)
    return o
def table(x,g,k,w=190,h=262): return f'<path d="M{x+16*k:.0f},{g-h*k:.0f}V{g:.0f}M{x+(w-16)*k:.0f},{g-h*k:.0f}V{g:.0f}" stroke="{WOOD2}" stroke-width="{15*k:.0f}"/><rect x="{x:.0f}" y="{g-(h+18)*k:.0f}" width="{w*k:.0f}" height="{20*k:.0f}" rx="{7*k:.0f}" fill="{WOOD}"/>'
def pendulum(x,g,k,look='b'):   # x: 가까운 발목. 성한 손으로 탁자를 짚고 아픈 팔을 늘어뜨려 흔든다
    kw=dict(near=(16,-4),far=(24,8),torso=66,head=62,look=look); tx=x+238*k; q=(tx+58*k,g-(262+18+12)*k)
    g1,_=man(x,g,k,arm=(-20,-20),grab2=q,**kw); s,J=man(x,g,k,arm=(0,0),grab2=q,**kw); sx,sy=J['sh']; hx,hy=J['ha']
    o=table(tx,g,k)+s; R=208*k
    for a in (-19,19): e=(sx+math.sin(rad(a))*R,sy+math.cos(rad(a))*R); m=(sx+math.sin(rad(a))*UA*k,sy+math.cos(rad(a))*UA*k); o+=f'<g opacity=".32"><path d="M{sx:.0f},{sy:.0f}L{e[0]:.0f},{e[1]:.0f}" stroke="{LOOK[look]["top2"]}" stroke-width="{24*k:.0f}" stroke-linecap="round"/><circle cx="{e[0]:.0f}" cy="{e[1]:.0f}" r="{13*k:.0f}" fill="{SK1}"/></g>'
    return o+f'<ellipse cx="{hx:.0f}" cy="{hy+34*k:.0f}" rx="{74*k:.0f}" ry="{15*k:.0f}" fill="none" stroke="{LINE}" stroke-width="{8*k:.1f}" stroke-dasharray="{1*k:.1f} {16*k:.1f}" stroke-linecap="round"/>'
def wall_climb(x,g,k,look='b',hh=700):   # 손가락으로 벽을 걸어 올라간다
    wx=x+172*k; q=(wx-14*k,g-630*k); s,J=man(x,g,k,torso=3,grab=q,arm2=(-4,4),elbow=-1,look=look,head=-8); d=''.join(f'<circle cx="{wx+13*k:.0f}" cy="{g-h*k:.0f}" r="{5.5*k:.1f}" fill="{LINE}"/>' for h in (440,474,508,542,576,610))
    return wall(wx,g,hh*k,26*k)+d+s
def wall_push(x,g,k,look='b'):   # 벽 짚고 팔굽혀펴기
    a=15; wx=x+252*k; s,J=man(x,g,k,near=(-a,-a),torso=a,head=a-2,grab=(wx-13*k,g-470*k),grab2=(wx-13*k,g-478*k),elbow=-1,look=look); return wall(wx,g,620*k,26*k)+s
def bike(x,g,k,look='c'):   # x: 크랭크 축
    q=lambda a,h:(x+a*k,g-h*k); C=(0,92); seat=(-96,322); bar=(150,372); r=44
    hp=(-90,Y(352)); t=rad(118); pd=lambda s:(C[0]+s*r*math.sin(t),C[1]-s*r*math.cos(t)); n,f=pd(1),pd(-1)
    an=(n[0]-14,Y(n[1]+26)); an2=(f[0]-14,Y(f[1]+26))
    A=ik(hp,an,TH,SK,1); B=ik(hp,an2,TH,SK,1); ln=lambda p,c,w:f'<path d="M'+'L'.join('{:.0f},{:.0f}'.format(*q(*z)) for z in p)+f'" fill="none" stroke="{c}" stroke-width="{w*k:.0f}" stroke-linecap="round" stroke-linejoin="round"/>'
    st='#4A4541'; o=ln([(-150,8),(176,8)],st,16)+ln([(-120,8),(-120,20)],st,14)+ln([C,(-78,300)],st,17)+ln([C,(118,214),(132,340)],st,17)+ln([(-60,40),(112,40)],st,14)
    fw=q(112,96); o+=f'<circle cx="{fw[0]:.0f}" cy="{fw[1]:.0f}" r="{70*k:.0f}" fill="#8FAE8C"/><circle cx="{fw[0]:.0f}" cy="{fw[1]:.0f}" r="{70*k:.0f}" fill="none" stroke="{st}" stroke-width="{11*k:.0f}"/><circle cx="{fw[0]:.0f}" cy="{fw[1]:.0f}" r="{12*k:.0f}" fill="{st}"/>'
    o+=ln([(-134,322),(-58,322)],'#6B4A2A',24)+ln([C,f],'#7A736C',12)+ln([(f[0]-20,f[1]),(f[0]+20,f[1])],'#7A736C',10); o+=ln([(132,340),bar],st,14)
    s,J=man(x,g,k,hip=hp,near=A,far=B,torso=34,grab=q(152,380),grab2=q(156,384),elbow=-1,look=look,head=16)
    return o+s+ln([C,n],'#7A736C',12)+ln([(n[0]-22,n[1]),(n[0]+22,n[1])],'#7A736C',10)+ln([bar,(166,392)],st,14)
def cushion(x,g,k,c='#C98F6B'): return f'<rect x="{x-62*k:.0f}" y="{g-34*k:.0f}" width="{150*k:.0f}" height="{34*k:.0f}" rx="{16*k:.0f}" fill="{c}"/>'
def balance(x,g,k,mode,look='d'):   # 발목 균형 연습 네 단계
    if mode==0: sh=g-495*k; t=(x+170*k,sh+22*k); return wall(t[0]+12*k,g,560*k,26*k)+man(x,g,k,far=(36,-30),arm=(4,10),grab2=t,look=look)[0]
    if mode==1: s,J=man(x,g,k,far=(36,-30),arm=(-34,-20),arm2=(40,52),look=look); hx,hy=J['hd']; return s+arc([(hx-30*k,hy-58*k),(hx+8*k,hy-86*k),(hx+48*k,hy-56*k)],k)
    if mode==2: return cushion(x,g,k)+man(x,g-26*k,k,far=(58,-4),torso=-3,arm=(-46,-34),arm2=(56,70),look=look)[0]
    s,J=man(x,g,k,near=(34,-16),far=(20,-62),torso=24,arm=(-52,-26),arm2=(52,78),look=look); return s+f'<path d="M{x-250*k:.0f},{g-14*k:.0f}Q{x-170*k:.0f},{g-120*k:.0f} {x-86*k:.0f},{g-26*k:.0f}" fill="none" stroke="{LINE}" stroke-width="{8*k:.1f}" stroke-dasharray="{1*k:.1f} {17*k:.1f}" stroke-linecap="round"/>'+man(x-290*k,g,k,near=(0,0),torso=4,look=look)[0].join(['<g opacity=".0">','</g>'])
def toe_pull(x,g,k,look='b'):   # x: 디딘(먼 쪽) 발목. 침대에 걸터앉아 발가락을 당긴다
    hp=(-TH,Y(176)); kn=(-88,Y(172)); an=(-6,Y(206)); toe=(38,Y(238)); _=0
    s,J=man(x,g,k,hip=hp,farp=((0,Y(176)),(0,0)),nearp=(kn,an),torso=22,head=30,look=look,grab=(x+40*k,g-256*k),grab2=(x+4*k,g-196*k),elbow=-1,pitch=-62); by=g-150*k
    return f'<rect x="{x-420*k:.0f}" y="{by:.0f}" width="{372*k:.0f}" height="{64*k:.0f}" rx="{16*k:.0f}" fill="#FFFDF6"/><rect x="{x-430*k:.0f}" y="{by+58*k:.0f}" width="{388*k:.0f}" height="{36*k:.0f}" rx="{6*k:.0f}" fill="{WOOD}"/><path d="M{x-70*k:.0f},{by+90*k:.0f}V{g:.0f}" stroke="{WOOD2}" stroke-width="{18*k:.0f}"/><path d="M{x-404*k:.0f},{by+90*k:.0f}V{g:.0f}" stroke="{WOOD2}" stroke-width="{18*k:.0f}"/><rect x="{x-420*k:.0f}" y="{by-6*k:.0f}" width="{190*k:.0f}" height="{70*k:.0f}" rx="{16*k:.0f}" fill="#A9C08F"/>'+s
def calf_wall(x,g,k,look='b'):   # x: 뒤에 둔(아픈) 발목. 뒤꿈치를 붙인 채 벽 쪽으로 기운다
    n=(-25,-25); hp=(294*math.sin(rad(25)),-294*math.cos(rad(25))); f=ik(hp,(196,0),TH,SK,1); wx=x+(hp[0]+212)*k; s,J=man(x,g,k,near=n,far=f,torso=13,head=9,grab=(wx-13*k,g-452*k),grab2=(wx-13*k,g-460*k),elbow=-1,look=look); return wall(wx,g,600*k,26*k)+s
def towel_raise(x,g,k,look='b'):   # 계단 끝에 수건을 말아 놓고 발가락을 걸친 채 뒤꿈치를 든다
    h=58; st=f'<path d="M{x+6*k:.0f},{g:.0f}V{g-h*k:.0f}H{x+230*k:.0f}V{g:.0f}Z" fill="{WOOD}"/><path d="M{x+6*k:.0f},{g-h*k:.0f}h{224*k:.0f}" stroke="{WOOD2}" stroke-width="{8*k:.0f}"/>'; tw=f'<circle cx="{x+46*k:.0f}" cy="{g-(h+15)*k:.0f}" r="{21*k:.0f}" fill="#FFFDF6"/><circle cx="{x+46*k:.0f}" cy="{g-(h+15)*k:.0f}" r="{13*k:.0f}" fill="none" stroke="{LINE}" stroke-width="{5*k:.1f}"/><circle cx="{x+46*k:.0f}" cy="{g-(h+15)*k:.0f}" r="{4*k:.0f}" fill="{LINE}"/>'
    wx=x+196*k; s,J=man(x-2*k,g-(h+22)*k,k,near=(1,1),torso=1,look=look,tip=28,grab=(wx-13*k,g-(h+455)*k),grab2=(wx-13*k,g-(h+462)*k)); return wall(wx,g-h*k,560*k,26*k)+st+tw+s+arc([(x-66*k,g-46*k),(x-78*k,g-96*k),(x-62*k,g-146*k)],k)

def band_row(x,g,k,look='b'):   # 가슴 높이에 건 밴드를 몸 쪽으로 당긴다
    kw=dict(near=(10,-6),far=(18,2),torso=0,look=look); _,J=man(x,g,k,**kw); sx,sy=J['sh']; hy=sy+58*k; wx=x+330*k; band=lambda a,b,o=1:f'<path d="M{a[0]:.0f},{a[1]:.0f}L{b[0]:.0f},{b[1]:.0f}" stroke="#D9A441" stroke-width="{9*k:.1f}" stroke-linecap="round" opacity="{o}"/>'
    h1=(sx+58*k,hy); far_=(sx+186*k,sy+34*k); q=(wx-2*k,hy)
    s,_=man(x,g,k,grab=h1,grab2=(h1[0]+16*k,h1[1]-4*k),elbow=-1,**kw)
    return wall(wx,g,600*k,26*k)+f'<circle cx="{wx:.0f}" cy="{hy:.0f}" r="{13*k:.0f}" fill="{WOOD2}"/>'+band(h1,q)+s+arc([(far_[0]-6*k,hy-46*k),(sx+118*k,hy-72*k),(sx+66*k,hy-50*k)],k)
def sit(x,g,k,look='b',torso=2,**kw):   # 의자에 앉은 자세
    s,J=man(x,g,k,near=(88,0),torso=torso,look=look,**(kw or dict(arm=(14,62)))); return chair(x-34*k,g,k,h=150)+s,J
def ice_walk(x,g,k,look='a'):   # 언 길 걷기: 살짝 숙이고, 무릎을 조금 굽히고, 두 발바닥을 모두 붙인다
    n=(25,-7); kn=(-math.sin(rad(n[1]))*SK,-math.cos(rad(n[1]))*SK); hp=(kn[0]-math.sin(rad(n[0]))*TH,kn[1]-math.cos(rad(n[0]))*TH); f=ik(hp,(-104,0),TH,SK,1)
    return man(x,g,k,near=n,far=f,torso=13,head=10,arm=(-30,-4),arm2=(40,66),look=look,glove='#7A3E22',hat='#C9762C',pack='#B5792F')
def descend(x,g,k,look='b',deg=17):   # 내리막: (x,g)는 앞발이 닿은 땅. 오른쪽 아래로 내려간다
    t=math.tan(rad(deg)); gy=lambda a:27+a*t; n=(33,-13); kn=(-math.sin(rad(n[1]))*SK,-math.cos(rad(n[1]))*SK); hp=(kn[0]-math.sin(rad(n[0]))*TH,kn[1]-math.cos(rad(n[0]))*TH); f=ik(hp,(-96,gy(-96)-27),TH,SK,1)
    P=lambda a,b:(x+a*k,g+(b-27)*k); h1=P(112,-318); h2=P(136,-330); t1=P(196,gy(196)); t2=P(236,gy(236))
    def pole(h,e): dx,dy=e[0]-h[0],e[1]-h[1]; L=math.hypot(dx,dy); return f'<path d="M{h[0]-dx/L*24*k:.1f},{h[1]-dy/L*24*k:.1f}L{e[0]:.1f},{e[1]:.1f}" stroke="#4A4541" stroke-width="{8*k:.1f}" stroke-linecap="round"/><path d="M{e[0]-dx/L*26*k-13*k:.1f},{e[1]-dy/L*26*k:.1f}h{26*k:.1f}" stroke="#4A4541" stroke-width="{7*k:.1f}" stroke-linecap="round"/><path d="M{h[0]-dx/L*24*k:.1f},{h[1]-dy/L*24*k:.1f}L{h[0]+dx/L*16*k:.1f},{h[1]+dy/L*16*k:.1f}" stroke="#C9762C" stroke-width="{14*k:.1f}" stroke-linecap="round"/>'
    s,J=man(x,g,k,near=n,far=f,torso=11,head=22,grab=h1,grab2=h2,elbow=-1,pitch=deg,pitch2=deg,look=look,hold=pole(h1,t1),hold2=pole(h2,t2),pack='#C0603A'); J.update(tip=t1,tip2=t2); return s,J
def step_down(x,g,k,look='b',h=48):   # x: 계단 위 발목. 낮은 계단에서 3초에 걸쳐 다른 발뒤꿈치를 내린다
    n=(57,-28); kn=(-math.sin(rad(n[1]))*SK,-math.cos(rad(n[1]))*SK); hp=(kn[0]-math.sin(rad(n[0]))*TH,kn[1]-math.cos(rad(n[0]))*TH); f=ik(hp,(86,h-4),TH,SK,1)
    s,J=man(x,g-h*k,k,near=n,far=f,torso=20,head=12,arm=(72,86),look=look,pitch2=-14); st=f'<rect x="{x-190*k:.0f}" y="{g-h*k:.0f}" width="{248*k:.0f}" height="{h*k:.0f}" rx="{5*k:.0f}" fill="{WOOD}"/><path d="M{x-190*k:.0f},{g-(h-4)*k:.0f}h{248*k:.0f}" stroke="{WOOD2}" stroke-width="{8*k:.0f}"/>'
    a=J['an2']; return st+s+arc([(a[0]+92*k,a[1]-150*k),(a[0]+102*k,a[1]-90*k),(a[0]+88*k,a[1]-34*k)],k),J
def front(x,g,k,look='b',bad=False,h=48):   # 앞에서 본 모습. x: 디딘 발목. 무릎이 발끝과 같은 쪽인지, 안으로 무너졌는지
    C=LOOK[look]; T=lambda a,b:f'{x+a*k:.1f},{g-b*k:.1f}'
    L=lambda ps,c,w:f'<path d="M'+'L'.join(T(*q) for q in ps)+f'" fill="none" stroke="{c}" stroke-width="{w*k:.1f}" stroke-linecap="round" stroke-linejoin="round"/>'
    hy=h+232; tl=10 if bad else 0; ky=h+140; K=(46,ky-4) if bad else (-3,ky); H1=(14,hy+(8 if bad else 0)); H2=(80,hy-(12 if bad else 0)); c=48+(10 if bad else 0); S=(c-(16 if bad else 0),hy+168)
    st=f'<rect x="{x-86*k:.0f}" y="{g-h*k:.0f}" width="{132*k:.0f}" height="{h*k:.0f}" rx="{5*k:.0f}" fill="{WOOD}"/><path d="M{x-86*k:.0f},{g-(h-4)*k:.0f}h{132*k:.0f}" stroke="{WOOD2}" stroke-width="{8*k:.0f}"/>'
    ft=lambda a,b,c_:f'<path d="M{T(a-19,b)}C{T(a-21,b+30)} {T(a+21,b+30)} {T(a+19,b)}Z" fill="{c_}" stroke="{c_}" stroke-width="{8*k:.1f}" stroke-linejoin="round"/>'
    o=st+L([H2,(88,h+112),(88,42)],C['leg2'],40)+ft(88,6,C['shoe2'])
    o+=L([(S[0],S[1]+8),(S[0],S[1]+44)],SK1,24)+f'<path d="M{T(S[0]-66,S[1])}Q{T(S[0],S[1]+22)} {T(S[0]+66,S[1])}L{T(H2[0]+10,H2[1]+10)}L{T(H1[0]-10,H1[1]+10)}Z" fill="{C["top"]}" stroke="{C["top"]}" stroke-width="{20*k:.1f}" stroke-linejoin="round"/>'
    for s_,hh in ((-1,H1),(1,H2)): sh=(S[0]+s_*68,S[1]-6); el=(sh[0]+s_*44,sh[1]-92); ha=(hh[0]+s_*16,hh[1]+28); o+=L([sh,el,ha],SK1,18)+L([sh,el,(el[0]*.35+ha[0]*.65,el[1]*.35+ha[1]*.65)],C['top2'],25)
    hx,hyy=S[0]-(4 if bad else 0),S[1]+74; o+=f'<circle cx="{x+hx*k:.1f}" cy="{g-(hyy+5)*k:.1f}" r="{36*k:.1f}" fill="{C["hair"]}"/><ellipse cx="{x+hx*k:.1f}" cy="{g-(hyy-5)*k:.1f}" rx="{27*k:.1f}" ry="{30*k:.1f}" fill="{SK1}"/>'
    o+=L([H1,H2],C['leg'],48)+L([H1,K,(0,h+36)],C['leg'],42)+ft(0,h+4,C['shoe'])
    return o,dict(kn=(x+K[0]*k,g-K[1]*k),an=(x,g-(h+30)*k),hd=(x+hx*k,g-hyy*k),toe=(x,g-(h+2)*k))
