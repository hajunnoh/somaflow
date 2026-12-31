"""몸무게가 그대로일 때 체중계 대신 볼 세 가지: 허리띠 구멍, 계단, 의자"""
from jobs3 import *
from jobs14 import *
from jobs10 import stand_front
from people import man, sit_stand, ik, TH, SK
LEATHER,LEATHER2,BRASS='#8A5A36','#6C4427','#E0B04A'
def belt(x,g,k,look='b'):   # 앞에서 본 사람과 크게 본 허리띠. 바늘이 한 칸 안쪽 구멍으로 옮겨 갔다
    s=stand_front(x,g,k,look,arms=((-104,400,-50,336),(104,400,50,336))); T=lambda a,b:(x+a*k,g-b*k)
    a,b=T(-52,350),T(52,334); s+=f'<rect x="{a[0]:.1f}" y="{a[1]:.1f}" width="{b[0]-a[0]:.1f}" height="{b[1]-a[1]:.1f}" rx="{4*k:.1f}" fill="{LEATHER}"/>'; c=T(0,342); s+=f'<rect x="{c[0]-13*k:.1f}" y="{c[1]-11*k:.1f}" width="{26*k:.1f}" height="{22*k:.1f}" rx="{4*k:.1f}" fill="none" stroke="{BRASS}" stroke-width="{6*k:.1f}"/>'
    for sx,hy in ((-50,336),(50,336)): h=T(sx,hy); s+=f'<circle cx="{h[0]:.1f}" cy="{h[1]:.1f}" r="{13.5*k:.1f}" fill="#E2B892"/>'
    small=k<.6; R=(200 if small else 128)*k; ox,oy=T(*((372,372) if small else (268,424))); q=(ox-R*.90,oy+R*(.18 if small else .44)); s+=f'<path d="M{c[0]+16*k:.1f},{c[1]:.1f}L{q[0]:.1f},{q[1]:.1f}" stroke="{LINE}" stroke-width="{6*k:.1f}" stroke-linecap="round" stroke-dasharray="{1*k:.1f} {15*k:.1f}"/>'
    cid=f'bl{int(x)}'; s+=f'<clipPath id="{cid}"><circle cx="{ox:.1f}" cy="{oy:.1f}" r="{R:.1f}"/></clipPath><circle cx="{ox:.1f}" cy="{oy:.1f}" r="{R+7*k:.1f}" fill="#FFFDF6"/><circle cx="{ox:.1f}" cy="{oy:.1f}" r="{R:.1f}" fill="#EFE6D2"/>'
    u=R/138; X=lambda v:ox+v*u; Yy=lambda v:oy+v*u; bh=62; o=f'<rect x="{X(-150):.1f}" y="{Yy(-bh/2):.1f}" width="{300*u:.1f}" height="{bh*u:.1f}" fill="{LEATHER}"/><path d="M{X(-150):.1f},{Yy(-bh/2+8):.1f}H{X(150):.1f}M{X(-150):.1f},{Yy(bh/2-8):.1f}H{X(150):.1f}" stroke="{LEATHER2}" stroke-width="{3*u:.1f}" stroke-dasharray="{9*u:.1f} {7*u:.1f}"/>'
    for v in (4,40,76,112): o+=f'<circle cx="{X(v):.1f}" cy="{Yy(0):.1f}" r="{7*u:.1f}" fill="#3F2716"/>'
    o+=f'<rect x="{X(-66):.1f}" y="{Yy(-52):.1f}" width="{62*u:.1f}" height="{104*u:.1f}" rx="{15*u:.1f}" fill="none" stroke="{BRASS}" stroke-width="{13*u:.1f}"/><path d="M{X(-66):.1f},{Yy(0):.1f}H{X(40):.1f}" stroke="{BRASS}" stroke-width="{11*u:.1f}" stroke-linecap="round"/>'
    return s+f'<g clip-path="url(#{cid})">{o}</g>'+arc([(X(8),Yy(-46)),(X(26),Yy(-96)),(X(56),Yy(-50))],u*1.05)
def climb(x,g,k,look='a'):   # 오른쪽으로 오르는 계단. 앞발은 셋째 칸, 뒷발은 둘째 칸
    w,h=140,76; n=5; xs=x-2.45*w*k; s=''.join(f'<rect x="{xs+i*w*k:.1f}" y="{g-(i+1)*h*k:.1f}" width="{w*k+1:.1f}" height="{(i+1)*h*k:.1f}" fill="#CDBFA4"/><rect x="{xs+i*w*k:.1f}" y="{g-(i+1)*h*k:.1f}" width="{w*k+1:.1f}" height="{9*k:.1f}" fill="#B9A987"/>' for i in range(n))
    near=(60,-7); kn=(math.sin(math.radians(7))*SK,-math.cos(math.radians(7))*SK); hp=(kn[0]-math.sin(math.radians(60))*TH,kn[1]-math.cos(math.radians(60))*TH); far=ik(hp,(-w,h-14),TH,SK,1)
    return s+man(xs+(2+.40)*w*k,g-3*h*k,k,near=near,far=far,torso=13,arm=(-30,-8),arm2=(34,64),look=look,pitch2=18)[0]
def scale3(P):
    F=[(belt,104,.80,.55,'R',34),(climb,10,.70,.42,'R',120),(lambda x,g,k:sit_stand(x,g,k,'c',cross=True),-25,.84,.60,'R',34)]; N=[('같은 바지에서','허리띠 구멍'),('이야기하면서','계단 세 층'),('팔짱 끼고 30초','의자에서 일어서기')]
    return trio(P,F[::-1],N[::-1]) if CFG['share'] else trio(P,F,N)   # 공유 그림은 제목 아래에 키가 낮은 의자를 둔다
JOBS={'scale':(scale3,['몸무게가 그대로라면','체중계 말고 세 가지'])}
