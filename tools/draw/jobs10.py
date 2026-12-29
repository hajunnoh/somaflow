"""회전근개가 불편할 때, 고관절이 아플 때 집에서 하는 네 가지"""
from jobs9 import *
BAND='#D9A441'
def stand_front(x,g,k,look='b',arms=((-90,378,-96,284),(90,378,96,284))):   # 앞에서 본 선 자세. arms: 그림 왼쪽, 오른쪽 팔의 (팔꿈치 x,높이, 손 x,높이)
    C=LOOK[look]; T=lambda a,b:f'{x+a*k:.1f},{g-b*k:.1f}'
    L=lambda ps,c,w:f'<path d="M'+'L'.join(T(*q) for q in ps)+f'" fill="none" stroke="{c}" stroke-width="{w*k:.1f}" stroke-linecap="round" stroke-linejoin="round"/>'
    ft=lambda a,c:f'<path d="M{T(a-18,6)}C{T(a-20,36)} {T(a+20,36)} {T(a+18,6)}Z" fill="{c}" stroke="{c}" stroke-width="{8*k:.1f}" stroke-linejoin="round"/>'
    o=''.join(L([(s*27,318),(s*31,174),(s*32,40)],C['leg'],42)+ft(s*34,C['shoe']) for s in (-1,1))
    o+=L([(0,500),(0,540)],SK1,26)+f'<path d="M{T(-62,488)}Q{T(0,512)} {T(62,488)}L{T(38,330)}L{T(-38,330)}Z" fill="{C["top"]}" stroke="{C["top"]}" stroke-width="{24*k:.1f}" stroke-linejoin="round"/>'+L([(-28,318),(28,318)],C['leg'],50)
    o+=f'<circle cx="{x:.1f}" cy="{g-574*k:.1f}" r="{36*k:.1f}" fill="{C["hair"]}"/><ellipse cx="{x:.1f}" cy="{g-565*k:.1f}" rx="{27*k:.1f}" ry="{30*k:.1f}" fill="{SK1}"/>'
    for s,(ex,ey,hx,hy) in zip((-1,1),arms): sh=(s*66,484); m=(ex*.35+hx*.65,ey*.35+hy*.65); o+=L([(ex,ey),(hx,hy)],SK1,20)+L([sh,(ex,ey),m],C['top2'],27)+f'<circle cx="{x+hx*k:.1f}" cy="{g-hy*k:.1f}" r="{13.5*k:.1f}" fill="{SK1}"/>'
    return o
def table_back(x,g,k,look='b'):   # 탁자에 두 손을 얹고 엉덩이를 뒤로 보내며 물러난다. x: 발목
    h=286; kw=dict(near=(-5,-5),torso=79,head=84,look=look); _,J=man(x,g,k,**kw); sx,sy=J['sh']; hy=g-(h+31)*k; q=(sx+math.sqrt(max((206*k)**2-(hy-sy)**2,1)),hy)
    s,J=man(x,g,k,grab=q,grab2=(q[0]+8*k,q[1]),elbow=-1,**kw); p=J['hip']
    return table(q[0]-26*k,g,k,w=170,h=h)+s+arc([(p[0]+64*k,p[1]-74*k),(p[0]+4*k,p[1]-92*k),(p[0]-58*k,p[1]-70*k)],k)
def wall_elbow(x,g,k,look='b'):   # 벽 옆에 서서 팔꿈치 바깥쪽으로 벽을 지그시 민다
    s=stand_front(x,g,k,look,((-90,378,-96,284),(92,380,14,372))); wx=x+106*k
    return wall(wx,g,640*k,28*k)+s+arc([(x+30*k,g-432*k),(x+58*k,g-446*k),(x+92*k,g-430*k)],k*.9)
def band_out(x,g,k,look='b'):   # 팔꿈치를 옆구리에 붙이고 밴드를 바깥으로 돌린다
    hy=g-374*k; hx=x+166*k; wx=x-214*k; tw=f'<rect x="{x+54*k:.0f}" y="{g-410*k:.0f}" width="{26*k:.0f}" height="{62*k:.0f}" rx="{11*k:.0f}" fill="#FFFDF6" stroke="{LINE}" stroke-width="{4*k:.1f}"/>'
    s=stand_front(x,g,k,look,((-90,378,-96,284),(92,378,166,374)))
    return wall(wx-26*k,g,600*k,26*k)+f'<circle cx="{wx:.0f}" cy="{hy:.0f}" r="{12*k:.0f}" fill="{WOOD2}"/>'+s+f'<path d="M{wx:.0f},{hy:.0f}L{hx:.0f},{hy:.0f}" stroke="{BAND}" stroke-width="{9*k:.1f}" stroke-linecap="round"/>'+tw+f'<circle cx="{hx:.1f}" cy="{hy:.1f}" r="{14*k:.1f}" fill="{SK1}"/>'+arc([(x+42*k,g-318*k),(x+104*k,g-296*k),(x+164*k,g-322*k)],k)
def bottle(x,y,k): return f'<rect x="{x-14*k:.1f}" y="{y-46*k:.1f}" width="{28*k:.1f}" height="{76*k:.1f}" rx="{8*k:.1f}" fill="#8FB8C6"/><rect x="{x-14*k:.1f}" y="{y-26*k:.1f}" width="{28*k:.1f}" height="{18*k:.1f}" fill="#EAF3F4"/><rect x="{x-8*k:.1f}" y="{y-58*k:.1f}" width="{16*k:.1f}" height="{14*k:.1f}" rx="{4*k:.1f}" fill="#4E7F92"/>'
def bottle_raise(x,g,k,look='b'):   # 물병을 엄지가 위로 가게 잡고 어깨 높이까지 든다
    kw=dict(near=(5,-3),far=(-4,-8),torso=0,head=2,look=look); _,J=man(x,g,k,arm=(84,88),arm2=(-4,8),**kw); h=J['ha']; lo=man(x,g,k,arm=(26,34),arm2=(-4,8),**kw)[1]['ha']
    s,_=man(x,g,k,arm=(84,88),arm2=(-4,8),hold=bottle(h[0],h[1],k),**kw); return s+arc([(lo[0]+44*k,lo[1]+6*k),(h[0]+40*k,(lo[1]+h[1])/2+8*k),(h[0]+34*k,h[1]+52*k)],k)
def cuff(P):
    L='b'; N=[('탁자에 손 얹고','물러나기 8번'),('팔꿈치로 벽을','10초씩 다섯 번'),('밴드를 바깥으로','10번씩 두 세트'),('물병 들고','어깨 높이까지')]; F=[L_(f,L) for f in (table_back,wall_elbow,band_out,bottle_raise)]
    if P: return trio(P,[(F[0],232,.80,.70),(F[1],22,.7,.62),(F[2],-24,.7,.62),(F[3],100,.7,.62)],N)
    S=CFG['share']; return row4(list(zip(F,(92,640,1040,1370) if not S else (92,664,1050,1390),(.74,)*4 if not S else (.70,.64,.64,.64),(240,646,1016,1440))),N,g=652 if not S else 654)
JOBS={'cuff':(cuff,['회전근개 운동,','쓰면서 지키는 네 가지'])}
def stand_wide(x,g,k,look='a',legs=((-31,-32),(31,32)),bend=0,arms=((-90,378,-96,284),(90,378,96,284)),lean=0,lift=None):
    """앞에서 본 다리. legs: 그림 왼쪽, 오른쪽의 (무릎 x, 발 x). bend: 몸을 낮춘 만큼. lift: (어느 쪽, 무릎 x, 무릎 높이, 발 x, 발 높이) 든 다리"""
    C=LOOK[look]; T=lambda a,b:f'{x+a*k:.1f},{g-b*k:.1f}'
    L=lambda ps,c,w:f'<path d="M'+'L'.join(T(*q) for q in ps)+f'" fill="none" stroke="{c}" stroke-width="{w*k:.1f}" stroke-linecap="round" stroke-linejoin="round"/>'
    ft=lambda a,b,c:f'<path d="M{T(a-18,b)}C{T(a-20,b+30)} {T(a+20,b+30)} {T(a+18,b)}Z" fill="{c}" stroke="{c}" stroke-width="{8*k:.1f}" stroke-linejoin="round"/>'
    d=-bend; o=''
    for s,(kx,fx) in zip((-1,1),legs):
        if lift and lift[0]==s: o+=ft(lift[3],lift[4],C['shoe2'])+L([(s*27+lean,318+d),(lift[1],lift[2]),(lift[3],lift[4]+34)],C['leg'],42)
        else: o+=L([(s*27+lean,318+d),(kx,174+d*.45),(fx,40)],C['leg'],42)+ft(fx,6,C['shoe'])
    q=lambda a,b:(a+lean,b+d)
    if C['bun']: o+=f'<circle cx="{x+lean*k:.1f}" cy="{g-(616+d)*k:.1f}" r="{15*k:.1f}" fill="{C["hair"]}"/>'
    o+=L([q(0,500),q(0,540)],SK1,26)+f'<path d="M{T(*q(-60,488))}Q{T(*q(0,512))} {T(*q(60,488))}L{T(*q(36,330))}L{T(*q(-36,330))}Z" fill="{C["top"]}" stroke="{C["top"]}" stroke-width="{24*k:.1f}" stroke-linejoin="round"/>'+L([q(-28,318),q(28,318)],C['leg'],50)
    o+=f'<circle cx="{x+lean*k:.1f}" cy="{g-(574+d)*k:.1f}" r="{36*k:.1f}" fill="{C["hair"]}"/><ellipse cx="{x+lean*k:.1f}" cy="{g-(565+d)*k:.1f}" rx="{27*k:.1f}" ry="{30*k:.1f}" fill="{SK1}"/>'
    for s,(ex,ey,hx,hy) in zip((-1,1),arms): e,h=q(ex,ey),q(hx,hy); m=(e[0]*.35+h[0]*.65,e[1]*.35+h[1]*.65); o+=L([e,h],SK1,20)+L([q(s*64,484),e,m],C['top2'],27)+f'<circle cx="{x+h[0]*k:.1f}" cy="{g-h[1]*k:.1f}" r="{13.5*k:.1f}" fill="{SK1}"/>'
    return o
HANDS=((-100,404,-40,338),(100,404,40,338))   # 두 손을 허리에
def knee_wall(x,g,k,look='a'):   # 벽 옆에 서서 벽 쪽 무릎을 굽혀 들고, 무릎 바깥으로 벽을 민다
    s=stand_wide(x,g,k,look,legs=((-22,-20),(31,32)),lift=(1,82,226,60,92),arms=HANDS,lean=-6); wx=x+106*k
    return wall(wx,g,640*k,28*k)+s+arc([(x+26*k,g-262*k),(x+56*k,g-280*k),(x+92*k,g-262*k)],k*.9)
def side_step(x,g,k,look='a'):   # 무릎을 살짝 굽힌 채 옆으로 걷는다
    s=stand_wide(x,g,k,look,legs=((-86,-104),(86,104)),bend=36,arms=HANDS)
    return s+arc([(x+150*k,g-70*k),(x+196*k,g-104*k),(x+240*k,g-66*k)],k)+ghost(f'<ellipse cx="{x+232*k:.0f}" cy="{g-14*k:.0f}" rx="{24*k:.0f}" ry="{13*k:.0f}" fill="{LOOK[look]["shoe"]}"/>',.45)
def hip(P):
    L='a'; N=[('무릎으로 벽 밀기','10초씩 다섯 번'),('엉덩이 들어 올리기','10번씩 두 세트'),('무릎 살짝 굽히고','옆으로 걷기 10걸음'),('높은 의자에서','앉았다 일어서기')]
    seat=lambda x,g,k:squat(x,g,k,L,box=True); F=[L_(knee_wall,L),L_(bridge,L),L_(side_step,L),seat]
    if P: return trio(P,[(F[0],16,.7,.62),(F[1],-140,.8,.92),(F[2],56,.7,.60),(F[3],20,.7,.66)],N)
    if CFG['share']: o=(1,0,2,3); return row4(list(zip([F[i] for i in o],(306,640,990,1390),(.67,.65,.63,.70),(213,640,1000,1396))),[N[i] for i in o],g=654)
    return row4(list(zip(F,(170,630,900,1336),(.74,.80,.72,.78),(184,510,906,1346))),N)
JOBS['hip']=(hip,['고관절이 아플 때,','집에서 하는 네 가지'])
def hand_head(x,g,k,look='b'):   # 저린 팔의 손을 머리 위에 얹는다
    s=stand_wide(x,g,k,look,legs=((-31,-32),(31,32)),arms=((-90,378,-96,284),(124,566,20,612)))
    return s+arc([(x+176*k,g-470*k),(x+186*k,g-548*k),(x+150*k,g-616*k)],k)
def chin_tuck(x,g,k,look='b'):   # x: 엉덩이. 낮은 베개를 베고 무릎을 세워 누워 턱을 살짝 당긴다
    s,J=man(x,g,k,hip=(0,Y(32)),torso=-90,head=-80,near=(134,28),arm=(84,131),look=look); hx,hy=J['hd']
    return matt(x-340*k,x+230*k,g,k)+f'<rect x="{hx-52*k:.0f}" y="{g-24*k:.0f}" width="{100*k:.0f}" height="{26*k:.0f}" rx="{11*k:.0f}" fill="#FFFDF6"/>'+s+arc([(hx-6*k,hy-62*k),(hx+34*k,hy-66*k),(hx+62*k,hy-44*k)],k*.9)
def neckdisc(P):
    L='b'; N=[('저린 팔의 손을','머리에 얹어 보기'),('누워서 턱','살짝 당기기 5초'),('밴드 당기기','10번씩 두 세트'),('걷기','하루 10분부터')]
    F=[L_(hand_head,L),L_(chin_tuck,L),L_(band_row,L),L_(walker,L)]
    if P: return trio(P,[(F[0],0,.7,.62),(F[1],-55,.74,.80),(F[2],160,.72,.60),(F[3],20,.72,.62)],N)
    S=CFG['share']; return row4(list(zip(F,(150,620,870,1400) if not S else (700,300,960,1430),(.74,.74,.70,.72) if not S else (.64,.62,.60,.66),(180,570,990,1400) if not S else (690,250,1030,1430))),N,g=652 if not S else 654)
JOBS['neckdisc']=(neckdisc,['목디스크로 팔이 저릴 때,','집에서 하는 네 가지'])
