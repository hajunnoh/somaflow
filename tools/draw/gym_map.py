"""마포의 구민 운동 시설 다섯 곳 약도와 공유 그림. 바탕은 fit_map.py와 같은 자료(run_map.json)를 쓴다.
시설과 역 출구 자리는 OpenStreetMap에서 읽었다. 좌표는 북위 37.553, 동경 126.917을 (0, 0)으로 둔 미터 단위이고 북쪽이 위다"""
import random
from art import CFG, CREAM, INK, LINE, card, cardw, lay, round_, scatter
from fit_map import RAIL
from people import *
from run_map import DATA, WATER
L5='#8E6BA8'   # 5호선
RAIL5=[(4380,1420),(3972,705),(3720,330),(3503,48),(3250,-520),(3040,-1010),(2840,-1235),(2560,-1475),(2150,-2010),(1370,-2902)]
STOPS=[(-1202,1174,'마포구청역','R',LINE),(-606,336,'망원역','R',LINE),(-295,-440,'합정역','B',LINE),(519,-583,'상수역','A',LINE),(2234,-595,'대흥역','A',LINE),(3040,-1010,'공덕역','R',LINE),(2560,-1475,'마포역','R',L5)]
# 시설: 자리(m), 역에서 오는 길, 이름
GYM=[(2815,-830,'공덕역 2번 출구에서 5분','누구나운동센터 공덕'),(2500,-1235,'마포역 2번 출구에서 3분','염리생활체육관'),(425,-963,'상수역 4번 출구에서 7분','당인구민체육센터'),(-410,-340,'합정역 8번 출구에서 3분','누구나운동센터 합정'),(-1761,402,'마포구청역 5번 출구에서 17분','마포구민체육센터')]
def pin(x,y,i,r,fs,up):
    t=y-up; return f'<path d="M{x:.0f},{y:.0f}L{x-r*.74:.0f},{t+r*.67:.0f}H{x+r*.74:.0f}Z" fill="{INK}"/><circle cx="{x:.0f}" cy="{t:.0f}" r="{r}" fill="{INK}"/><text x="{x:.0f}" y="{t:.0f}" dy=".36em" font-size="{fs}" font-weight="800" fill="#FFFFFF" text-anchor="middle">{i}</text>'
def gyms(P):
    if CFG['share']: return share()
    W,H,fs=lay(P); x0,y1,k=(-2230,1560,.168) if P else (-2500,1520,.262); cut=560 if P else H; z=28 if P else 27
    q=lambda p:((p[0]-x0)*k,(y1-p[1])*k); d=lambda ps:'M'+'L'.join('%.1f,%.1f'%q(p) for p in ps)
    area=lambda key,c:f'<path d="{"".join(d(p)+"Z" for p in DATA[key])}" fill="{c}"/>'
    line=lambda ps,c,w:f'<path d="{"".join(d(p) for p in ps)}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
    b=line(DATA['road'],'#FFFFFF',5 if P else 8)+area('park','#CFDFBD')+area('river',WATER)+area('isle','#C2D6AE')+area('bridge','#FFFDF6')+line(DATA['stream'],WATER,10 if P else 18)
    b+=line([RAIL5],CREAM,17 if P else 20)+line([RAIL5],L5,9 if P else 11)+line([RAIL],CREAM,17 if P else 20)+line([RAIL],LINE,9 if P else 11)
    b=f'<clipPath id="cut"><rect width="{W}" height="{cut}"/></clipPath><g clip-path="url(#cut)">{b}</g>'
    def name(x,y,t,size,at='middle',c='#6B4A22'): return f'<text x="{x:.0f}" y="{y:.0f}" dy=".35em" font-size="{size}" font-weight="700" fill="{c}" stroke="#FFFDF6" stroke-width="8" stroke-linejoin="round" paint-order="stroke" text-anchor="{at}">{t}</text>'
    x,y=q((-1500,-1250) if P else (-1350,-1150)); b+=name(x,y,'한강',z+4,c='#5E8493')
    for sx,sy,t,side,c in STOPS:
        x,y=q((sx,sy)); r=11 if P else 13; b+=f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r}" fill="{c}"/><circle cx="{x:.0f}" cy="{y:.0f}" r="{r*.54:.0f}" fill="{CREAM}"/>'
        b+=name(x+r+10,y+(4 if t=='공덕역' else 0),t,z,'start') if side=='R' else name(x,y+(-31 if side=='A' else 33),t,z)
    at=[(1178,350),(944,758),(556,676),(622,352),(36,322)]
    for i,(gx,gy,u,t) in enumerate(GYM,1):
        x,y=q((gx,gy))
        if P: b+=pin(x,y,i,20,25,34)
        else:
            w=cardw(u,t,fs); cx,cy=at[i-1]; cx=min(cx,W-26-w); b+=pin(x,y,i,27,31,50)+card(round(cx),cy,w,u,t,fs=fs)+f'<circle cx="{round(cx)+1}" cy="{cy+1}" r="24" fill="{INK}" stroke="#FFFDF6" stroke-width="5"/><text x="{round(cx)+1}" y="{cy+1}" dy=".36em" font-size="27" font-weight="800" fill="#FFFFFF" text-anchor="middle">{i}</text>'
        if P:
            yy=584+(i-1)*121; b+=f'<g filter="url(#sh)"><rect x="36" y="{yy}" width="928" height="106" rx="20" fill="{CREAM}"/></g><circle cx="92" cy="{yy+53}" r="30" fill="{INK}"/><text x="92" y="{yy+53}" dy=".36em" font-size="34" font-weight="800" fill="#FFFFFF" text-anchor="middle">{i}</text>'
            b+=f'<text x="146" y="{yy+42}" font-size="32" font-weight="600" fill="#9A5A1E">{u}</text><text x="146" y="{yy+87}" font-size="42" font-weight="700" fill="{INK}" letter-spacing="-0.5">{t}</text>'
    return b,{'bg':'#F8F2E5'}
def treadmill(x,g,k):   # x: 가까운 발목
    s=man(x,g-30*k,k,near=(24,4),far=(-16,-38),torso=6,arm=(34,112),arm2=(-40,30),look='d',pitch2=38)[0]
    return f'<path d="M{x+212*k:.0f},{g-18*k:.0f}L{x+262*k:.0f},{g-372*k:.0f}" stroke="#4A4541" stroke-width="{20*k:.0f}" stroke-linecap="round"/><path d="M{x+262*k:.0f},{g-350*k:.0f}L{x+168*k:.0f},{g-322*k:.0f}" stroke="#4A4541" stroke-width="{16*k:.0f}" stroke-linecap="round"/><rect x="{x+226*k:.0f}" y="{g-430*k:.0f}" width="{66*k:.0f}" height="{66*k:.0f}" rx="{12*k:.0f}" fill="#6B8E8C" transform="rotate(12 {x+259*k:.0f} {g-397*k:.0f})"/><rect x="{x-250*k:.0f}" y="{g-30*k:.0f}" width="{500*k:.0f}" height="{34*k:.0f}" rx="{17*k:.0f}" fill="#4A4541"/><rect x="{x-232*k:.0f}" y="{g-34*k:.0f}" width="{420*k:.0f}" height="{10*k:.0f}" rx="{5*k:.0f}" fill="#8B8279"/>'+s
def share():
    R=random.Random(4); b='<path d="M-40,560C300,470 620,520 900,500C1200,480 1420,430 1640,470V930H-40Z" fill="#DCE8CF"/>'
    b+=scatter(round_,40,1560,lambda x:600,13,130,220,['#8FAE7E','#7E9F70','#A1BC8C'],R)+'<path d="M-40,730C400,690 1100,700 1640,722V930H-40Z" fill="#E3CFAE"/>'
    return b+treadmill(820,836,.90)+bike(1270,770,.74,'c'),{'bg':'#F4F1E2'}
JOBS={'gyms':(gyms,['하루 3,500원이면 됩니다,','마포 구민 운동 시설'])}
