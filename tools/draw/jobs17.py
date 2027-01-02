"""운동 뒤 근육통, 혈압이 높을 때, 척추측만증: 모두 세 장면"""
from jobs7 import trio
from jobs16 import *
from people import *
SORE=([(walker,0,.80,.55,'R',34),(wall_push,150,.72,.50,'R',120),(lambda x,g,k:squat(x,g,k,'b',box=True),-20,.80,.56,'R',34)],[('뻐근한 이틀 동안','가볍게 걷기'),('다리가 뻐근하면','팔과 등 먼저'),('편하게 앉아지면','가볍게 다시')])
BP=([(lambda x,g,k:sit(x,g,k,'a',torso=0),0,.86,.60,'R',34),(walker,0,.80,.55,'R',120),(lambda x,g,k:sit_stand(x,g,k,'c'),-25,.84,.60,'R',34)],[('앉아서 5분 쉬고','혈압부터 재기'),('이야기할 수 있게','걸어서 데우기'),('일어설 때','길게 내쉬기')])
SCO=([(walker,0,.80,.55,'R',34),(band_row,0,.74,.52,'R',120),(bird_dog,45,.68,.50,'R',34)],[('숨이 조금 차게','밖에서 걷기'),('어깨를 내리고','밴드 당기기'),('몸통을 버티며','팔다리 뻗기')])
def only(f):   # 그림만 돌려준다(관절 자리까지 돌려주는 함수가 있다)
    def h(x,g,k): r=f(x,g,k); return r if isinstance(r,str) else r[0]
    return h
def mk(D,o=(2,1,0)):   # o: 공유 그림의 순서. 제목 아래에 키가 낮은 장면을 둔다
    def go(P): F=[(only(f),*r) for f,*r in D[0]]; r=o if CFG['share'] else (0,1,2); return trio(P,[F[i] for i in r],[D[1][i] for i in r])
    return go
JOBS={'sore':(mk(SORE,(1,0,2)),['운동 뒤 근육통,','이렇게 보내세요']),'bp':(mk(BP,(0,1,2)),['혈압이 높을 때','근력운동하는 순서']),'sco':(mk(SCO),['척추측만증이 있어도','이어 갈 세 가지'])}
