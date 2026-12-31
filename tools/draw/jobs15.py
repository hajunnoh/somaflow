"""담이 왔을 때 조금씩 자주 하는 세 가지, 저녁을 먹고 10분 걷기"""
from jobs3 import *
from jobs14 import *
from jobs10 import stand_front
from jobs11 import cardc, roads, smoke
from people import man, walker
def head(p,q,c,w):   # 화살촉. p에서 q 쪽으로 가는 선의 끝
    a=math.atan2(q[1]-p[1],q[0]-p[0]); s=w*2.3; r=lambda d:(q[0]-math.cos(a+d)*s,q[1]-math.sin(a+d)*s)
    return '<path d="M'+'L'.join('%.1f,%.1f'%z for z in (r(.62),q,r(-.62)))+f'" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
def eyeroll(x,g,k,look='b'):   # x: 엉덩이. 낮은 베개를 베고 누워 눈부터, 고개가 따라 구른다
    s,J=man(x,g,k,hip=(0,Y(32)),torso=-90,head=-86,near=(134,28),arm=(84,131),look=look); hx,hy=J['hd']; rx,ry=26*k,66*k
    pt=lambda d:(hx+rx*math.cos(rad(d)),hy-4*k+ry*math.sin(rad(d))); w=7.5*k; A=[pt(d) for d in range(-152,60,6)]
    ring='<path d="M'+'L'.join('%.1f,%.1f'%p for p in A)+f'" fill="none" stroke="{LINE}" stroke-width="{w:.1f}" stroke-linecap="round" stroke-linejoin="round"/>'+head(A[-3],A[-1],LINE,w)+head(A[2],A[0],LINE,w)
    return matt(x-340*k,x+230*k,g,k)+f'<rect x="{hx-52*k:.0f}" y="{g-24*k:.0f}" width="{100*k:.0f}" height="{26*k:.0f}" rx="{11*k:.0f}" fill="#FFFDF6"/>'+s+ring
def shrug(x,g,k,look='b'):   # 들이쉬며 올린 어깨를 내쉬며 툭 내려놓는다
    s=stand_front(x,g,k,look,arms=((-88,380,-94,286),(88,380,94,286))); w=8.5*k; o=''
    for d in (-1,1):
        X=x+d*142*k; o+=f'<path d="M{X:.1f},{g-560*k:.1f}V{g-448*k:.1f}" stroke="{LINE}" stroke-width="{w:.1f}" stroke-linecap="round"/>'+head((X,g-500*k),(X,g-444*k),LINE,w)
    return s+o
def lean(x,g,k,look='b'):   # x: 발목. 의자에 앉아 탁자에 팔과 이마를 얹고, 등 쪽으로 숨을 들이쉰다
    tx=x+86*k; s,J=man(x,g,k,near=(88,0),torso=47,head=74,look=look,grab=(x+268*k,g-296*k),grab2=(x+236*k,g-296*k)); sh,hp=J['sh'],J['hip']
    mx,my=(sh[0]*.62+hp[0]*.38,sh[1]*.62+hp[1]*.38); u=(sh[0]-hp[0],sh[1]-hp[1]); L=math.hypot(*u); u=(u[0]/L,u[1]/L); n=(u[1],-u[0]); o=''
    for i,(q,h) in enumerate(((52,50),(80,60))):
        c=(mx+n[0]*q*k,my+n[1]*q*k); a=(c[0]-u[0]*h*k-n[0]*16*k,c[1]-u[1]*h*k-n[1]*16*k); b=(c[0]+u[0]*h*k-n[0]*16*k,c[1]+u[1]*h*k-n[1]*16*k); m=(c[0]+n[0]*16*k,c[1]+n[1]*16*k)
        o+=f'<path d="M{a[0]:.1f},{a[1]:.1f}Q{m[0]:.1f},{m[1]:.1f} {b[0]:.1f},{b[1]:.1f}" fill="none" stroke="{LINE}" stroke-width="{7.5*k:.1f}" stroke-linecap="round" opacity="{1-.4*i}"/>'
    return chair(x-34*k,g,k,h=150)+table(tx,g,k,w=230)+s+o
def stiff(P): return trio(P,[(eyeroll,-52,.84,.90,'R',34),(shrug,0,.86,.55,'R',120),(lean,42,.86,.80,'R',34)],[('누워서','눈부터 돌리기'),('내쉬며','어깨 툭 내려놓기'),('탁자에 엎드려','등으로 숨 쉬기')])
JOBS={'stiff':(stiff,['담이 왔을 때,','조금씩 자주 세 가지'])}
# ---- 저녁을 먹고 10분 걷기: 불 켜진 집에서 가로등까지 갔다가 돌아온다
def lamp(x,y,s): return f'<circle cx="{x}" cy="{y-s:.0f}" r="{s*.42:.0f}" fill="#FFE9AE" opacity=".22"/><circle cx="{x}" cy="{y-s:.0f}" r="{s*.22:.0f}" fill="#FFE9AE" opacity=".40"/><path d="M{x},{y}V{y-s:.0f}" stroke="#3A4250" stroke-width="{s*.045:.1f}" stroke-linecap="round"/><path d="M{x-s*.06:.0f},{y}H{x+s*.06:.0f}" stroke="#3A4250" stroke-width="{s*.06:.1f}" stroke-linecap="round"/><circle cx="{x}" cy="{y-s:.0f}" r="{s*.085:.0f}" fill="#FFF6D6"/>'
def night(W,h,seed,n):   # 별
    r=random.Random(seed); return ''.join(f'<circle cx="{r.uniform(30,W-30):.0f}" cy="{r.uniform(20,h):.0f}" r="{r.uniform(1.6,3.6):.1f}" fill="#FFF6DC" opacity="{r.uniform(.45,.95):.2f}"/>' for _ in range(n))
def moon(x,y,r): return f'<circle cx="{x}" cy="{y}" r="{r*1.7:.0f}" fill="#FFF1C9" opacity=".18"/><circle cx="{x}" cy="{y}" r="{r}" fill="#FFF1C9"/>'
def trail(p,c='#FFF3D2'): return f'<path d="{smooth(p)}" fill="none" stroke="{c}" stroke-width="9" stroke-linecap="round" stroke-dasharray="1 25"/>'
def home(x,y,s): return f'<rect x="{x+s*.20:.0f}" y="{y-s*1.02:.0f}" width="{s*.13:.0f}" height="{s*.34:.0f}" fill="#8E6A49"/>'+smoke(x+s*.265,y-s*1.02,s)+house(x,y,s)   # 불 켜진 집
NIGHT=['#46604F','#527058','#3E5648']
def dinner(P):
    W,H,fs=lay(P); r=random.Random(12); C=[('숟가락을 놓고','신발부터 신기'),('이야기하며 걸을 만큼','가로등까지 5분'),('돌아서서 5분','설거지는 그다음')]
    ex={'bg':'url(#dsky)','extra':sky('#3C4B70','#7F8AA3','#EBCBA6','dsky')}
    if P:
        b=night(W,300,3,26)+moon(806,132,56)+ridge([(-40,430),(220,372),(520,410),(800,352),(1040,392)],W,H,'#76859A')+ridge([(-40,520),(300,486),(640,508),(1040,470)],W,H,'#62786F')
        b+=scatter(round_,560,980,lambda x:566,7,110,170,NIGHT,r)+ridge([(-40,580),(400,552),(1040,560)],W,H,'#5B7A62')
        b+=roads([([(250,1010),(430,1020),(640,980),(760,890),(700,790),(560,730),(520,660),(600,590)],64)],'#DCCBA6','#B9A780')
        b+=scatter(round_,760,980,lambda x:760,3,150,190,NIGHT,r)+scatter(round_,30,330,lambda x:690,4,130,180,NIGHT,r)+lamp(700,626,240)
        b+=home(196,1010,270)+walker(560,1010,.44,'d')+walker(448,1030,.42,'c')+scatter(round_,850,1000,lambda x:1150,2,140,170,NIGHT,r)
        return b+card(36,1052,cardw(*C[0],fs),*C[0],fs=fs)+card(round(1000-30-cardw(*C[1],fs)),1052,cardw(*C[1],fs),*C[1],fs=fs)+card(52,430,cardw(*C[2],fs),*C[2],fs=fs),ex
    b=night(W,300,5,34)+moon(1390,140,56)+ridge([(-40,470),(300,410),(640,452),(980,384),(1300,424),(1640,372)],W,H,'#76859A')+ridge([(-40,570),(420,536),(860,560),(1260,512),(1640,528)],W,H,'#62786F')
    b+=scatter(round_,470,1150,lambda x:634,13,120,184,NIGHT,r)+scatter(round_,1330,1600,lambda x:634,5,130,190,NIGHT,r)+ridge([(-40,650),(420,626),(900,640),(1640,612)],W,H,'#5B7A62')
    b+=roads([([(290,716),(420,772),(700,788),(980,776),(1190,734),(1262,690)],62)],'#DCCBA6','#B9A780')+lamp(1300,700,270)
    b+=home(236,716,250)+walker(806,800,.45,'d')+walker(690,806,.43,'c')
    up=10 if CFG['share'] else 0; b+=cardc(236,746-up*2,*C[0],fs)+cardc(760,360,*C[1],fs)+cardc(1330,744-up*2,*C[2],fs)
    if CFG['share']: ex.update(share=dict(tc='#FFFDF6',sc='#F3DDB0'))
    return b,ex
JOBS['dinner']=(dinner,['저녁 먹고 10분,','설거지보다 먼저'])
