"""마포 체력인증센터 두 곳의 약도와 공유 그림. 강과 공원, 찻길은 run_map.json을 함께 쓰고 6호선과 센터 자리는 여기에 적는다.
모두 공개 지도 OpenStreetMap에서 읽은 자리이고, 좌표는 북위 37.553, 동경 126.917을 (0, 0)으로 둔 미터 단위다. 북쪽이 위다"""
import random
from art import CFG, CREAM, INK, LINE, card, cardw, lay, round_, scatter
from people import sit_stand, watch
from run_map import DATA, WATER
RAIL=[(-1437,2503),(-1521,2308),(-1561,1908),(-1550,1641),(-1526,1537),(-1466,1455),(-1320,1325),(-1201,1169),(-470,136),(-334,-386),(-297,-443),(-249,-472),(118,-566),(1510,-623),(1651,-616),(1932,-499),(2048,-493),(3914,-1519)]
# 역: 자리(m), 이름, 이름표를 놓을 쪽
STOPS=[(-1202,1174,'마포구청역','R'),(-606,336,'망원역','R'),(-295,-440,'합정역','A'),(519,-583,'상수역','A'),(1319,-615,'광흥창역','A'),(2234,-595,'대흥역','A')]
CENTER=[(425,-963,'상수역 4번 출구에서 걸어서 7분','서강 체력인증센터'),(-1761,402,'마포구청역 5번 출구에서 걸어서 17분','망원 체력인증센터')]
def base(P):
    W,H,fs=lay(P); x0,y1,k=(-2130,1660,.213) if P else (-3010,1790,.27); cut=770 if P else H
    q=lambda p:((p[0]-x0)*k,(y1-p[1])*k); d=lambda ps:'M'+'L'.join('%.1f,%.1f'%q(p) for p in ps)
    area=lambda key,c:f'<path d="{"".join(d(p)+"Z" for p in DATA[key])}" fill="{c}"/>'
    line=lambda ps,c,w,x='':f'<path d="{"".join(d(p) for p in ps)}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"{x}/>'
    b=line(DATA['road'],'#FFFFFF',6 if P else 8)+area('park','#CFDFBD')+area('river',WATER)+area('isle','#C2D6AE')+area('bridge','#FFFDF6')+line(DATA['stream'],WATER,13 if P else 18)
    b+=line([RAIL],CREAM,20)+line([RAIL],LINE,11)
    return f'<clipPath id="cut"><rect width="{W}" height="{cut}"/></clipPath><g clip-path="url(#cut)">{b}</g>',q,W,H,fs
def centers(P):
    if CFG['share']: return share()
    b,q,W,H,fs=base(P); z=30 if P else 27
    def name(x,y,t,size,at='middle',c='#6B4A22'): return f'<text x="{x:.0f}" y="{y:.0f}" dy=".35em" font-size="{size}" font-weight="700" fill="{c}" stroke="#FFFDF6" stroke-width="8" stroke-linejoin="round" paint-order="stroke" text-anchor="{at}">{t}</text>'
    x,y=q((-1050,-1010) if P else (-1230,-900)); b+=name(x,y,'한강',z+4,c='#5E8493')
    for sx,sy,t,side in STOPS:
        x,y=q((sx,sy)); b+=f'<circle cx="{x:.0f}" cy="{y:.0f}" r="13" fill="{LINE}"/><circle cx="{x:.0f}" cy="{y:.0f}" r="7" fill="{CREAM}"/>'
        b+=name(x+24,y,t,z,'start') if side=='R' else name(x,y-34,t,z)
    for i,(cx,cy,u,t) in enumerate(CENTER,1):
        x,y=q((cx,cy)); r=23 if P else 30; top=y-(38 if P else 58)
        b+=f'<path d="M{x:.0f},{y:.0f}L{x-r*.74:.0f},{top+r*.67:.0f}H{x+r*.74:.0f}Z" fill="{INK}"/><circle cx="{x:.0f}" cy="{top:.0f}" r="{r}" fill="{INK}"/><text x="{x:.0f}" y="{top:.0f}" dy=".36em" font-size="{28 if P else 34}" font-weight="800" fill="#FFFFFF" text-anchor="middle">{i}</text>'
        w=cardw(u,t,fs)
        if P: b+=card(60,805+(i-1)*190,880,u,f'{i}. {t}',fs=fs)
        else: b+=card(round(x+44) if i==1 else 60,round(y-24) if i==1 else round(y+26),w,u,t,fs=fs)
    return b,{'bg':'#F8F2E5'}
def share():   # 의자에서 일어서기를 재는 모습
    R=random.Random(4); b='<path d="M-40,560C300,470 620,520 900,500C1200,480 1420,430 1640,470V930H-40Z" fill="#DCE8CF"/>'
    b+=scatter(round_,40,1560,lambda x:600,13,130,220,['#8FAE7E','#7E9F70','#A1BC8C'],R)+'<path d="M-40,730C400,690 1100,700 1640,722V930H-40Z" fill="#C2D6AE"/>'
    b+=sit_stand(1010,820,1.02,look='b',cross=True)+watch(1360,420,92,30)
    return b,{'bg':'#F4F1E2'}
JOBS={'fit':(centers,['마포 체력인증센터,','무료로 재 보는 내 체력'])}
