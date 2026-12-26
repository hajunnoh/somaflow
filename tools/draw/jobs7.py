"""집에서 하는 운동: 허리디스크, 오십견, 협착증, 골반, 발목, 족저근막염"""
from jobs6 import *
def trio(P,F,cards,win=None,g=652,n3=True,kl=1,fsl=(29,38)):
    """F: (그리는 함수, 가운데 보정, 가로 크기 배율, 세로 크기, 세로 그림에서 카드 자리 'R'/'L', 세로 카드 높이)"""
    W,H,_=lay(P); S=CFG['share']; N=len(F)
    if P:
        fs=(36,43); b=''
        if N==4:
            b=room(0,0,440,600,500)+room(500,0,440,600,501)+room(0,600,1040,1200,500)+room(500,600,1040,1200,501)+f'<path d="M0,600H1000M500,0V1200" stroke="{CREAM}" stroke-width="12"/>'
            for i,(fn,off,kx,kp,*_) in enumerate(F): cx,gy=250+500*(i%2),440+600*(i//2); b+=fn(cx-off*kp,gy,kp); w=cardw(*cards[i],fs); b+=card(round(cx-w/2),gy+10,w,*cards[i],fs=fs)
            return b,{}
        for i,(fn,off,kx,kp,sd,cy) in enumerate(F):
            y0=i*400; gy=y0+346; b+=room(0,y0,gy,y0+400,1000)+(f'<path d="M0,{y0}h1000" stroke="{CREAM}" stroke-width="12"/>' if i else ''); cx=300 if sd=='R' else 640
            b+=fn(cx-off*kp,gy,kp); w=cardw(*cards[i],fs); b+=card(1000-30-w if sd=='R' else 30,y0+cy,w,*cards[i],fs=fs)
        return b,{}
    b=room(0,-10,g,920,1610); sw=W/N
    if win and not S: b+=window(*win)
    for i,(fn,off,kx,*_) in enumerate(F):
        k=kx*(.80 if S and kx>.70 else 1); cx=sw*(i+.5); b+=fn(cx-off*k,g,k); w=cardw(*cards[i],fsl); b+=card(round(min(max(cx-w/2,24),W-24-w)),g+76,w,*cards[i],fs=fsl)
    return b,{}
L_=lambda f,look,**kw:(lambda x,g,k:f(x,g,k,look,**kw))
def discmoves(P): return trio(P,[(L_(prone,'b'),-30,.745,.80,'R',34),(L_(supine,'b'),10,.76,.80,'R',34),(L_(side,'b',mode='pillow'),-15,.76,.80,'R',34)],[('엎드려 쉬다가','팔꿈치로 가슴 세우기'),('등을 대고 누워','무릎 하나씩 당기기'),('옆으로 누워','무릎 사이에 베개')],win=(560,110,480,250))
def shoulder(P): return trio(P,[(L_(pendulum,'b'),183,.80,.70,'R',120),(L_(wall_climb,'b',hh=684),78,.76,.49,'R',120),(L_(wall_push,'b'),130,.80,.55,'R',120)],[('아픈 시기','시계추처럼 흔들기'),('굳는 시기','손가락으로 벽 오르기'),('풀리는 시기','벽 짚고 팔굽혀펴기')])
def stenosis(P): return trio(P,[(L_(supine,'e',both=True),-55,.84,.84,'R',34),(L_(sit_stand,'e'),-25,.84,.655,'R',120),(L_(bike,'e'),15,.80,.53,'R',120)],[('20초씩 세 번','무릎 당겨 안기'),('8~10번씩 두 번','앉았다 일어서기'),('가볍게 10분부터','실내 자전거')],win=(120,120,400,230))
def pelvis(P): return trio(P,[(L_(side,'d'),-15,.76,.78,'L',34),(L_(bridge,'d'),-140,.86,.90,'R',34),(L_(one_leg,'d'),88,.78,.55,'R',120)],[('한쪽에 10번씩','옆으로 누워 다리 들기'),('편해지면 한 발씩','엉덩이 들어 올리기'),('10초씩 세 번','한 발로 서서 버티기')],win=(500,110,460,250))
def anklemoves(P):
    B=lambda m:(lambda x,g,k:balance(x,g,k,m)); return trio(P,[(B(0),80,.78,.64),(B(1),15,.78,.64),(B(2),15,.78,.64),(B(3),12,.78,.62)],[('1~2주','벽 짚고 한 발 서기'),('3~4주','손 떼고 고개 돌리기'),('5~6주','방석 위에서 서기'),('7~8주','뛰어서 2초 멈추기')],fsl=(28,34))
def plantarmoves(P): return trio(P,[(L_(toe_pull,'a'),-185,.80,.72,'R',34),(L_(calf_wall,'a'),170,.78,.56,'R',120),(L_(towel_raise,'a'),75,.72,.455,'R',120)],[('일어나기 전 2분','발가락 당기기'),('뒤꿈치는 바닥에','벽 짚고 종아리 늘리기'),('이틀에 한 번','수건 위 뒤꿈치 들기')])
JOBS={'discmoves':(discmoves,['허리디스크,','편한 자세부터']),'shouldermoves':(shoulder,['오십견 운동,','시기마다 다르게']),'stenosismoves':(stenosis,['협착증,','집에서 하는 세 가지']),'pelvicmoves':(pelvis,['골반을 받쳐 주는','세 가지 운동']),'anklemoves':(anklemoves,['발목 삔 뒤,','8주 균형 연습']),'plantarmoves':(plantarmoves,['족저근막염,','하루 세 가지'])}
