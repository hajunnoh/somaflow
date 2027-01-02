"""종아리에 쥐가 날 때: 세 장면"""
from jobs7 import trio
from jobs17 import only
from people import *
F=[(toe_pull,0,.80,.58,'R',34),(calf_wall,120,.72,.50,'R',120),(heel_raise,0,.74,.52,'R',34)]
C=[('쥐가 난 순간','발끝 당기기'),('잠들기 전','벽 밀며 늘리기'),('낮에 틈틈이','뒤꿈치 들기')]
def cramp(P):
    r=(0,1,2); return trio(P,[(only(F[i][0]),*F[i][1:]) for i in r],[C[i] for i in r])
JOBS={'cramp':(cramp,['종아리에 쥐가 나면','당기고, 딛고 서세요'])}
