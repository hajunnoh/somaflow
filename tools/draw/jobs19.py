"""달릴 때 숨쉬기와 옆구리 통증, 햄스트링을 다친 뒤: 모두 세 장면"""
from jobs7 import trio
from jobs17 import only
from people import *
def rest(x,g,k):   # 걸으며 손으로 옆구리를 누르고 몸을 조금 숙인다
    return man(x,g,k,near=(16,6),far=(-12,-26),torso=17,head=14,arm=(-52,66),arm2=(10,24),look='b',pitch2=30)
RUN=([(walker,0,.80,.55,'R',34),(runner,0,.78,.54,'R',120),(rest,0,.80,.55,'R',34)],[('걸어서 5분','숨부터 데우기'),('한 문장을 말할 만큼','천천히 달리기'),('옆구리가 아프면','누르고 길게 내쉬기')])
def breath(P):
    F,N=RUN; F=[(only(f),d,.55 if CFG['share'] else kx,*r) for f,d,kx,*r in F]; return trio(P,F,N)   # 공유 그림은 제목에 머리가 닿지 않게 조금 작게
HAM=([(walker,0,.80,.55,'R',34),(bridge,0,.74,.50,'R',120),(hinge,0,.78,.54,'R',34)],[('며칠 지나 편해지면','짧은 걸음으로 걷기'),('누워서 천천히','엉덩이 들기'),('통증이 가벼우면','숙였다 일어서기')])
def ham(P):
    r=(1,2,0) if CFG['share'] else (0,1,2); return trio(P,[(only(HAM[0][i][0]),*HAM[0][i][1:]) for i in r],[HAM[1][i] for i in r])
JOBS={'breath':(breath,['달릴 때 숨쉬기,','말할 수 있는 만큼']),'ham':(ham,['햄스트링을 다쳤다면','쉬기만 하지 마세요'])}
