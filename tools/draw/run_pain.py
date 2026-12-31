"""달리다 아픈 여섯 자리: 달리는 사람 한 명에 자리마다 이름표를 단다"""
from jobs6 import *
from people import man
def spot(p,q,r=17):   # 아픈 자리 p에서 이름표 쪽 q까지 잇는 선과 점
    return f'<path d="M{p[0]:.0f},{p[1]:.0f}L{q[0]:.0f},{q[1]:.0f}" stroke="{CREAM}" stroke-width="10" stroke-linecap="round"/><path d="M{p[0]:.0f},{p[1]:.0f}L{q[0]:.0f},{q[1]:.0f}" stroke="{LINE}" stroke-width="5" stroke-linecap="round"/><circle cx="{p[0]:.0f}" cy="{p[1]:.0f}" r="{r}" fill="{CREAM}"/><circle cx="{p[0]:.0f}" cy="{p[1]:.0f}" r="{r*.66:.0f}" fill="{LINE}"/>'
def mix(a,b,t): return (a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t)
def pain(P):
    W,H,fs=lay(P); S=CFG['share']; L='d'
    if P: k,x,g=1.12,372,960
    elif S: k,x,g=.98,1010,790
    else: k,x,g=1.10,652,800
    man_,J=man(x,g,k,near=(-16,-40),far=(66,-12),torso=10,arm=(44,134),arm2=(-50,42),look=L,tip=26,pitch2=-4)
    hip,kn,an,kn2,an2=J['hip'],J['kn'],J['an'],J['kn2'],J['an2']
    if P: b=sun(800,150,66)+ridge([(-40,440),(240,372),(560,420),(820,324),(1040,360)],W,H,'#D6E1D3')+ridge([(-40,630),(360,580),(700,616),(1040,540)],W,H,'#C6D6BF')+''.join(meta(a,c,s,q) for a,c,s,q in ((70,770,330,'#8FAE7E'),(176,762,250,'#A1BC8C'),(890,730,360,'#7E9F70'),(980,740,280,'#8FAE7E')))+f'<path d="M-40,{g-70}Q400,{g-120} 1040,{g-96}V{H+20}H-40Z" fill="#B4CA9C"/><path d="M-40,{g-34}Q420,{g-58} 1040,{g-44}V{g+60}Q500,{g+34} -40,{g+66}Z" fill="#E7D5AE"/><path d="M-40,{g+66}Q500,{g+34} 1040,{g+60}V{H+20}H-40Z" fill="#A9C08F"/>'
    else: b=('' if S else sun(1330,130,58))+ridge([(-40,430),(260,370),(560,410),(900,300),(1180,352),(1440,262),(1640,310)],W,H,'#D6E1D3')+ridge([(-40,560),(400,528),(800,540),(1200,470),(1640,452)],W,H,'#C6D6BF')+''.join(meta(a,c,s,q) for a,c,s,q in (((70,640,250,'#8FAE7E'),(150,632,200,'#A1BC8C')) if not S else ())+((1470,600,280,'#7E9F70'),(1556,604,230,'#8FAE7E')))+f'<path d="M-40,{g-78}Q700,{g-128} 1640,{g-150}V{H+20}H-40Z" fill="#B4CA9C"/><path d="M-40,{g-34}Q760,{g-54} 1640,{g-78}V{g+36}Q760,{g+34} -40,{g+58}Z" fill="#E7D5AE"/><path d="M-40,{g+58}Q760,{g+34} 1640,{g+36}V{H+20}H-40Z" fill="#A9C08F"/>'
    b+=man_
    f=lambda a,dx,dy:(a[0]+dx*k,a[1]+dy*k)
    p={'hip':f(hip,-8,6),'out':f(kn,-2,2),'ach':f(an,-14,-16),'front':f(kn2,16,-6),'shin':mix(kn2,an2,.52),'sole':f(an2,8,24)}
    N={'hip':('골반 옆','고관절'),'out':('무릎 바깥쪽','장경인대'),'ach':('발뒤꿈치 위','아킬레스건'),'front':('무릎 앞쪽','러너스니'),'shin':('정강이 안쪽','신스플린트'),'sole':('발바닥','족저근막')}
    h=fs[0]*1.28+fs[1]*1.22+36; cw=lambda n:cardw(*N[n],fs)
    if P: C={'hip':(26,372),'out':(26,588),'ach':(26,796),'front':(W-26-cw('front'),500),'shin':(W-26-cw('shin'),692),'sole':(W-26-cw('sole'),876)}
    elif S: C={'out':(700,430),'ach':(560,600),'front':(1346,384),'shin':(1324,562)}
    else: C={'hip':(250,292),'out':(214,466),'ach':(150,640),'front':(1040,330),'shin':(1070,500),'sole':(1040,668)}
    o=''
    for n,(cx,cy) in C.items():
        w=cw(n); left=cx+w/2<p[n][0]; q=(cx+w-6 if left else cx+6,cy+h/2); o+=spot(p[n],q,15 if S else 17)
    for n,(cx,cy) in C.items(): o+=card(round(cx),round(cy),cw(n),*N[n],fs=fs)
    return b+o,{}
JOBS={'runpain':(pain,['달리다 아픈 자리,','이름과 처음 할 일'])}
