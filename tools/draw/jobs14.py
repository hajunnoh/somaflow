"""스쿼트와 데드리프트를 하면 허리가 아플 때: 막대로 확인하기, 상자까지 앉기, 발판 위에서 들기"""
from jobs7 import *
L='b'
def stick(x,g,k):   # 뒤통수와 등, 꼬리뼈에 막대를 대고 숙이기. 한 손은 허리 뒤에서 막대를 잡는다
    s,J=man(x,g,k,near=(34,-9),torso=62,arm=(-38,-150),look=L)
    hx,hy=J['hip']; sx,sy=J['sh']; d=math.hypot(sx-hx,sy-hy); ux,uy=(sx-hx)/d,(sy-hy)/d; nx,ny=uy,-ux; o=37*k; e=60*k   # 머리 쪽을 조금 더 띄운다
    a=(hx-ux*52*k+nx*o,hy-uy*52*k+ny*o); b=(sx+ux*132*k+nx*e,sy+uy*132*k+ny*e)
    return s.replace('<!--arm-->','')+f'<path d="M{a[0]:.1f},{a[1]:.1f}L{b[0]:.1f},{b[1]:.1f}" stroke="#A8743C" stroke-width="{12*k:.1f}" stroke-linecap="round"/>'
def boxsquat(x,g,k): return squat(x,g,k,L,box=True,bellk=True)
def raised(x,g,k):   # 케틀벨을 발판 위에 두고 들기
    a=dict(near=(52,-13),torso=47,arm=(0,4),look=L); s,J=man(x,g,k,**a); bx,by=J['ha2'][0]+2*k,J['ha2'][1]-2*k; q=1.12*k; t=by+BH*q
    return f'<rect x="{bx-70*k:.0f}" y="{t:.0f}" width="{140*k:.0f}" height="{g-t:.0f}" rx="{6*k:.0f}" fill="{WOOD}"/><path d="M{bx-70*k:.0f},{t+26*k:.0f}h{140*k:.0f}" stroke="{WOOD2}" stroke-width="{5*k:.0f}"/>'+bell(bx,by,q,1)+s
BH=86
def lifts(P): return trio(P,[(stick,30,.84,.65,'R',120),(boxsquat,-10,.84,.76,'R',120),(raised,36,.84,.67,'R',120)],[('먼저 확인하기','막대를 대고 숙이기'),('스쿼트는','상자에 닿을 때까지만'),('데드리프트는','발판 위에서 들기')],win=(560,110,480,230))
JOBS={'lifts':(lifts,['스쿼트와 데드리프트만 하면','허리가 아프다면'])}
