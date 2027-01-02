"""손목이 아플 때: 책상에서 손목 곧게, 벽 밀기, 탁자 밀기"""
from jobs7 import trio
from jobs17 import only
from people import *
def work(x,g,k,look='b'):   # 탁자에 팔뚝을 얹고 마우스를 쥔 사람. x: 앉은 사람의 발목
    tx=x-20*k; top=g-(262+18)*k; h=(tx+58*k,top-13*k)
    s,_=sit(x,g,k,look,torso=3,grab=h,grab2=(h[0]+14*k,h[1]),elbow=-1)
    mouse=f'<rect x="{h[0]+2*k:.0f}" y="{top-15*k:.0f}" width="{42*k:.0f}" height="{16*k:.0f}" rx="{8*k:.0f}" fill="#4A4541"/>'
    sc=f'<path d="M{tx+214*k:.0f},{top:.0f}v{-34*k:.0f}" stroke="#4A4541" stroke-width="{12*k:.0f}"/><rect x="{tx+206*k:.0f}" y="{top-178*k:.0f}" width="{16*k:.0f}" height="{150*k:.0f}" rx="{6*k:.0f}" fill="#4A4541"/>'
    return s+table(tx,g,k,w=250)+sc+mouse
def table_push(x,g,k,look='b'):   # 탁자를 짚고 팔굽혀펴기
    a=34; tx=x+330*k; q=(tx+20*k,g-(262+18+12)*k); s,_=man(x,g,k,near=(-a,-a),torso=a,head=a-4,grab=q,grab2=(q[0]+10*k,q[1]),elbow=-1,look=look,tip=24); return table(tx,g,k,w=170)+s
W=([(work,20,.78,.58,'R',34),(wall_push,130,.72,.50,'R',120),(table_push,180,.70,.50,'R',34)],[('마우스는 몸 가까이','손목을 곧게 두기'),('편해지면','벽 짚고 밀기'),('그다음에','탁자 짚고 밀기')])
def wrist(P):
    r=(0,1,2); return trio(P,[(only(W[0][i][0]),*W[0][i][1:]) for i in r],[W[1][i] for i in r])
JOBS={'wrist':(wrist,['손목이 아플 때,','쓰는 법부터 바꾸세요'])}
SUG=([(walker,0,.80,.55,'R',34),(band_row,0,.74,.52,'R',120),(lambda x,g,k:sit_stand(x,g,k,'c'),-25,.84,.60,'R',34)],[('밥을 먹고 나서','숨이 조금 차게 걷기'),('하루 걸러','힘쓰는 운동 더하기'),('오래 앉았다면','30분마다 일어서기')])
def sugar(P):
    r=(2,0,1) if CFG['share'] else (0,1,2); return trio(P,[(only(SUG[0][i][0]),*SUG[0][i][1:]) for i in r],[SUG[1][i] for i in r])
JOBS['sugar']=(sugar,['당뇨가 있다면 걷기에','힘쓰는 운동을 더하세요'])
