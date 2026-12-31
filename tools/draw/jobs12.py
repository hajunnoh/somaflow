"""소매틱 운동: 느끼고, 움직이고, 쌓고"""
from jobs7 import *
def lying(x,g,k,look='b',**kw):   # x: 엉덩이. 무릎을 세우고 누운 모습, 머리는 왼쪽
    hp=(0,Y(30)); n=ik(hp,(150,0),TH,SK,1); s,J=man(x,g,k,hip=hp,near=n,far=n,torso=-90,head=-86,arm=(86,92),look=look,**kw)
    return quilt(x-318*k,x+232*k,g,k)+f'<rect x="{x-296*k:.0f}" y="{g-13*k:.0f}" width="{100*k:.0f}" height="{17*k:.0f}" rx="{8*k:.0f}" fill="#FFFDF6"/>'+s
def touch(x,g,k,look='b'):   # 바닥에 닿는 자리 넷: 뒤통수, 등, 골반, 발바닥
    c,r=(29,22) if k>.9 else (42,25)   # 세로 그림은 바닥이 좁아 번호를 요에 붙인다
    return lying(x,g,k,look)+''.join(f'<circle cx="{x+a*k:.0f}" cy="{g+c*k:.0f}" r="{r*k:.0f}" fill="{LINE}"/><text x="{x+a*k:.0f}" y="{g+(c+r*.44)*k:.0f}" text-anchor="middle" font-size="{r*1.28*k:.0f}" font-weight="700" fill="#FFFEF9">{i+1}</text>' for i,a in enumerate((-246,-138,8,162)))
def clock(x,g,k,look='b'):   # 골반 시계: 배꼽 쪽이 12시, 꼬리뼈 쪽이 6시. 그 사이를 오간다
    cx,cy,r=x-78*k,g-196*k,92*k; t=lambda a,s:f'<text x="{a:.0f}" y="{cy+13*k:.0f}" text-anchor="middle" font-size="{38*k:.0f}" font-weight="700" fill="{INK}">{s}</text>'
    d=dots((cx+34*k,cy+r+8*k),(x-16*k,g-64*k),k)+f'<circle cx="{cx:.0f}" cy="{cy:.0f}" r="{r:.0f}" fill="#FFFEF9" stroke="{WOOD}" stroke-width="{8*k:.0f}"/>'
    d+=''.join(f'<circle cx="{cx+math.cos(rad(a))*r*.80:.1f}" cy="{cy+math.sin(rad(a))*r*.80:.1f}" r="{3.4*k:.1f}" fill="#B9AB93"/>' for a in range(0,360,30) if a not in (0,180))
    h=15*k; y0=cy; a0,a1=cx-26*k,cx+36*k
    d+=f'<path d="M{a0:.1f},{y0:.1f}H{a1:.1f}M{a0+h:.1f},{y0-h:.1f}L{a0:.1f},{y0:.1f}L{a0+h:.1f},{y0+h:.1f}M{a1-h:.1f},{y0-h:.1f}L{a1:.1f},{y0:.1f}L{a1-h:.1f},{y0+h:.1f}" fill="none" stroke="{LINE}" stroke-width="{8*k:.1f}" stroke-linecap="round" stroke-linejoin="round"/>'
    return lying(x,g,k,look)+d+t(cx-r*.62,12)+t(cx+r*.68,6)
def push_up(x,g,k,look='b'):   # 벽에 붙인 의자에서 발로 바닥을 밀며 일어서기
    return wall(x-229*k,g,500*k,26*k)+sit_stand(x,g,k,look)+''.join(arc([(x+a*k,g+8*k),(x+a*k,g+24*k),(x+a*k,g+46*k)],k) for a in (0,38))
def somatic(P): return trio(P,[(touch,-45,.84,.92,'R',34),(clock,-45,.84,.92,'R',34),(push_up,-25,.84,.655,'R',120)],[('느끼고','닿는 자리 세기'),('움직이고','골반을 시계처럼'),('쌓고','바닥 밀고 일어서기')],win=(120,120,360,210))
JOBS={'somatic':(somatic,['소매틱 운동,','힘을 더하기 전에'])}
