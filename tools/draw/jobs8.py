"""목·어깨 일주일 운동, 빙판길 걸음, 내리막 걸음, 계단 내려오기"""
from jobs7 import *
from jobs3 import snowpine
DK='#8A4A17'
def lead(a,b,r=9):   # 이름표에서 몸으로 이어지는 점선. b: 몸의 한 점
    d=math.hypot(b[0]-a[0],b[1]-a[1]); e=(b[0]-(b[0]-a[0])/d*r*1.5,b[1]-(b[1]-a[1])/d*r*1.5)
    return f'<path d="M{a[0]:.0f},{a[1]:.0f}L{e[0]:.0f},{e[1]:.0f}" stroke="{DK}" stroke-width="5" stroke-linecap="round" stroke-dasharray="1 12"/><circle cx="{b[0]:.0f}" cy="{b[1]:.0f}" r="{r}" fill="{CREAM}" stroke="{DK}" stroke-width="5"/>'
def note(x,y,a,b,fs,to,side):   # side: 이름표의 어느 변에서 선이 나가는지
    w=cardw(a,b,fs); h=fs[0]*1.28+fs[1]*1.22+36; s={'R':(x+w,y+h/2),'L':(x,y+h/2),'T':(x+w/2,y),'B':(x+w/2,y+h)}[side[0]]
    if len(side)>1: s=(x+w*side[1],s[1])
    return lead(s,to)+card(round(x),round(y),w,a,b,fs=fs)
def neckweek(P):
    N=[('밴드를 몸 쪽으로','당기기'),('의자에서','앉았다 일어나기'),('벽을 짚고','가볍게 밀기'),('하루 20~30분','나누어 걷기')]; L='b'
    fn=[L_(band_row,L),L_(sit_stand,L),L_(wall_push,L),lambda x,g,k:walker(x,g,k,L)]; off=[160,-25,130,0]
    if P:
        b=room(0,0,440,600,500)+room(500,0,440,600,501)+room(0,600,1040,1200,500)+outside(500,600,1040,1200,501)+f'<path d="M0,600H1000M500,0V1200" stroke="{CREAM}" stroke-width="12"/>'; fs=(36,43)
        for i in range(4): cx,gy=250+500*(i%2),440+600*(i//2); k=.62; b+=fn[i](cx-off[i]*k,gy,k); w=cardw(*N[i],fs); b+=card(round(cx-w/2),gy+10,w,*N[i],fs=fs)
        return b,{}
    g=652; b=room(0,-10,g,920,1204)+outside(1204,-10,g+0,920,406)+f'<path d="M1204,-10V920" stroke="#B98A57" stroke-width="16"/>'; fs=(29,38)
    for i,cx in enumerate((218,604,970,1406)): k=.79; b+=fn[i](cx-off[i]*k,g,k); w=cardw(*N[i],fs); b+=card(round(cx-w/2),g+76,w,*N[i],fs=fs)
    return b,{}
def icewalk(P):
    W,H,_=lay(P); r=random.Random(4); x,g,k=(400,850,1.13) if P else (800,742,1.0)
    b=f'<rect width="{W}" height="{H}" fill="#E3EDF0"/>'+(f'<circle cx="150" cy="330" r="52" fill="#FBE7B8"/>' if P else '<circle cx="250" cy="150" r="54" fill="#FBE7B8"/>')
    if P: b+=ridge([(-40,560),(180,470),(420,540),(640,450),(840,520),(1040,470)],W,H,'#D1DDE0')+ridge([(-40,680),(300,630),(620,670),(1040,620)],W,H,'#E0E8E9')+''.join(snowpine(a,d,s) for a,d,s in ((60,742,190),(150,752,140),(930,742,210),(840,752,150)))+f'<rect y="742" width="{W}" height="{H}" fill="#F1F5F4"/><path d="M-20,800Q300,770 1020,806V930Q520,900 -20,936Z" fill="#C4DAE2"/><path d="M60,826H250M640,832H900M520,884H640M90,900H190" stroke="#EAF4F7" stroke-width="9" stroke-linecap="round"/>'
    else: b+=ridge([(-40,420),(240,330),(520,410),(860,300),(1160,390),(1400,310),(1640,380)],W,H,'#D1DDE0')+ridge([(-40,560),(400,500),(860,550),(1300,490),(1640,530)],W,H,'#E0E8E9')+''.join(snowpine(a,d,s) for a,d,s in ((70,640,190),(170,650,140),(1530,640,210),(1430,650,150),(1310,646,110)))+f'<rect y="636" width="{W}" height="{H}" fill="#F1F5F4"/><path d="M-20,694Q800,664 1620,698V818Q800,786 -20,822Z" fill="#C4DAE2"/><path d="M160,720H420M1040,722H1330M980,772H1120M330,786H520" stroke="#EAF4F7" stroke-width="9" stroke-linecap="round"/>'
    s,J=ice_walk(x,g,k); a,c=J['an2'],J['an']; y=g+26*k; b+=f'<ellipse cx="{(a[0]+c[0])/2+8*k:.0f}" cy="{g+3*k:.0f}" rx="{150*k:.0f}" ry="{13*k:.0f}" fill="#9DBBC6" opacity=".55"/>'+s
    b+=f'<path d="M{a[0]+10*k:.0f},{y:.0f}H{c[0]+10*k:.0f}M{a[0]+10*k:.0f},{y-9:.0f}v18M{c[0]+10*k:.0f},{y-9:.0f}v18" stroke="{DK}" stroke-width="6" stroke-linecap="round"/>'; mid=((a[0]+c[0])/2+10*k,y); fs=(36,43) if P else (31,40)
    sh=(J['sh'][0]+8*k,J['sh'][1]+70*k); ft=(a[0]-6*k,a[1]+10*k); kn=(J['kn'][0]+8*k,J['kn'][1]); ha=J['ha2']; hd=(J['sh'][0]+24*k,J['sh'][1]+30*k)
    if P: b+=note(560,150,'몸은','살짝 앞으로',fs,hd,('B',.2))+note(1000-26-cardw('손은','주머니에서 빼고',fs),440,'손은','주머니에서 빼고',fs,ha,'L')+note(1000-26-cardw('무릎은','조금 굽히고',fs),640,'무릎은','조금 굽히고',fs,kn,'L')+note(40,985,'발은','바닥 전체로 디디고',fs,ft,('T',.6))+note(570,985,'보폭은','10~20% 작게',fs,mid,('T',.12))
    else: b+=note(1010,96,'몸은','살짝 앞으로',fs,hd,'L')+note(1120,306,'손은','주머니에서 빼고',fs,ha,'L')+note(1060,520,'무릎은','조금 굽히고',fs,kn,'L')+note(250,560,'발은','바닥 전체로 디디고',fs,ft,'R')+note(990,738,'보폭은','10~20% 작게',fs,mid,'L')
    return b,{}
def downwalk(P):
    W,H,_=lay(P); t=math.tan(rad(17)); x,g,k=(500,800,1.08) if P else (720,612,.98); Y0=lambda a:g+(a-x)*t; R=random.Random(9)
    b=f'<rect width="{W}" height="{H}" fill="#EAF1E9"/>'+(sun(830,120,54) if P else sun(1390,120,56))
    if P: b+=ridge([(-40,300),(200,210),(420,330),(700,430),(1040,360)],W,H,'#D3DFD0')+ridge([(-40,450),(260,410),(600,560),(1040,600)],W,H,'#C2D4BC')
    else: b+=ridge([(-40,190),(220,110),(520,250),(900,400),(1240,330),(1640,250)],W,H,'#D3DFD0')+ridge([(-40,300),(380,330),(900,520),(1300,560),(1640,520)],W,H,'#C2D4BC')
    tr=((40,1.0),(118,.74),(900,1.05),(972,.8)) if P else ((60,1.0),(150,.78),(246,1.06),(1420,1.1),(1520,.86),(1320,.7)); b+=''.join(conifer(a,Y0(a)+8,190*q,R.choice(PINE)) for a,q in tr)
    b+=f'<path d="M-20,{Y0(-20):.0f}L{W+20},{Y0(W+20):.0f}V{H+20}H-20Z" fill="#B98F5E"/><path d="M-20,{Y0(-20):.0f}L{W+20},{Y0(W+20):.0f}" stroke="#8FAE7E" stroke-width="22"/>'
    for _ in range(26 if not P else 20):
        a=R.uniform(0,W); d=R.uniform(50,360); yy=Y0(a)+d
        if yy<H-14: b+=f'<ellipse cx="{a:.0f}" cy="{yy:.0f}" rx="{R.uniform(7,17):.0f}" ry="{R.uniform(5,10):.0f}" fill="#A67C4C" opacity=".75"/>'
    s,J=descend(x,g+8,k,'d'); hd=J['hd']; eye=(hd[0]+26*k,hd[1]+4*k); e=(x+(400 if P else 570)*k,0); e=(e[0],Y0(e[0])-10); b+=f'<path d="M{eye[0]+14:.0f},{eye[1]+8:.0f}L{e[0]:.0f},{e[1]:.0f}" stroke="{DK}" stroke-width="5" stroke-dasharray="14 14" stroke-linecap="round" opacity=".65"/>'+s+f'<circle cx="{e[0]:.0f}" cy="{e[1]:.0f}" r="10" fill="{CREAM}" stroke="{DK}" stroke-width="5"/>'
    a,c=J['an2'],J['an']; m=lambda p:(p[0]+16*k,p[1]+44*k); p1,p2=m(a),m(c); b+=f'<path d="M{p1[0]:.0f},{p1[1]:.0f}L{p2[0]:.0f},{p2[1]:.0f}M{p1[0]:.0f},{p1[1]-9:.0f}v18M{p2[0]:.0f},{p2[1]-9:.0f}v18" stroke="{CREAM}" stroke-width="6" stroke-linecap="round"/>'
    mid=((p1[0]+p2[0])/2,(p1[1]+p2[1])/2); kn=(J['kn'][0]-6*k,J['kn'][1]+4*k); tip=J['tip']; fs=(35,42) if P else (31,40)
    if P: b+=note(1000-26-cardw('눈은','두세 걸음 앞에',fs),330,'눈은','두세 걸음 앞에',fs,((eye[0]+e[0])/2+10,(eye[1]+e[1])/2),('B',.3))+note(22,470,'무릎은','조금 굽히고',(33,38),kn,('B',.6))+note(60,960,'보폭은','절반으로',fs,mid,('T',.7))+note(1000-26-cardw('스틱은','발보다 먼저 짚고',fs),1030,'스틱은','발보다 먼저 짚고',fs,(tip[0]+2,tip[1]+4),('T',.2))
    else: b+=note(1090,220,'눈은','두세 걸음 앞에',fs,((eye[0]+e[0])/2-30,(eye[1]+e[1])/2-26),'L')+note(300,340,'무릎은','조금 굽히고',fs,kn,'R')+note(400,742,'보폭은','절반으로',fs,mid,('T',.8))+note(856,756,'스틱은','발보다 먼저 짚고',fs,(tip[0]+2,tip[1]+4),('T',.12))
    return b,{}
def badge(x,y,r,ok):
    c='#5F8A5A' if ok else '#B5533A'; p=f'M{x-r*.42:.0f},{y+r*.04:.0f}L{x-r*.10:.0f},{y+r*.36:.0f}L{x+r*.46:.0f},{y-r*.34:.0f}' if ok else f'M{x-r*.34:.0f},{y-r*.34:.0f}L{x+r*.34:.0f},{y+r*.34:.0f}M{x+r*.34:.0f},{y-r*.34:.0f}L{x-r*.34:.0f},{y+r*.34:.0f}'
    return f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r:.0f}" fill="{c}"/><path d="{p}" fill="none" stroke="#fff" stroke-width="{r*.22:.0f}" stroke-linecap="round" stroke-linejoin="round"/>'
def stepdown(P):
    A=lambda x,g,k:step_down(x,g,k,'d')[0]
    def G(x,g,k): s,J=front(x,g,k,'d'); a=J['kn']; return s+f'<path d="M{a[0]:.0f},{a[1]-6*k:.0f}V{J["toe"][1]-4*k:.0f}" stroke="#F3C34A" stroke-width="{9*k:.0f}" stroke-dasharray="{1*k:.0f} {17*k:.0f}" stroke-linecap="round"/>'+badge(a[0]-112*k,a[1]+0*k,34*k,True)
    def B(x,g,k): s,J=front(x,g,k,'d',bad=True); a=J['kn']; return s+arc([(a[0]-104*k,a[1]-4*k),(a[0]-74*k,a[1]-18*k),(a[0]-36*k,a[1]-4*k)],k)+badge(a[0]-160*k,a[1]+0*k,34*k,False)
    return trio(P,[(A,-20,.98,.565,'R',120),(G,20,.98,.575,'R',120),(B,20,.98,.575,'R',120)],[('3초에 걸쳐','뒤꿈치가 닿을 때까지'),('무릎이','발끝과 같은 쪽'),('무릎이','안쪽으로 무너짐')],fsl=(30,38))
JOBS={'neckweek':(neckweek,['목과 어깨를 위한','일주일 운동']),'icewalk':(icewalk,['빙판길,','이렇게 걸으세요']),'downwalk':(downwalk,['내리막,','이렇게 걸으세요']),'stepdown':(stepdown,['계단 내려오기,','무릎은 이 방향으로'])}
