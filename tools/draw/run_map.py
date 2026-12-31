"""마포 러닝코스 약도. 경의선숲길, 홍제천, 한강을 잇는 한 바퀴와 난지캠핑장, 효창동까지 가는 길을 담는다.
강과 공원, 달리는 길은 run_map.json(공개 지도 OpenStreetMap)에서 읽는다. 좌표는 북위 37.553, 동경 126.917을 (0, 0)으로 둔 미터 단위이고 북쪽이 위다"""
import json, os, random
from art import CFG, CREAM, INK, LINE, card, cardw, lay, meta, scatter
from people import man
DATA=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'run_map.json'),encoding='utf-8'))
BLUE='#2A5DA6'; GREEN='#3F6B3C'; WATER='#CFE1E8'
# 이름표: 자리(m), 글, 글자 크기, 색. 달리는 길과 숫자를 가리지 않는 곳에 둔다
NAMES={False:[(-3150,330,'한강',30,'#5E8493'),(-420,880,'홍제천',25,'#5E8493'),(1010,1640,'연남동 끝, 왕복 6.5km',23),(-960,-10,'망원한강공원',24),(-2430,-430,'성산대교',21),(-1180,-1330,'양화대교',21),(560,-2060,'서강대교',21),(1690,-2160,'마포대교',21),(2600,-1590,'마포나들목',23),
              (-3760,1190,'난지캠핑장',24,BLUE),(-3760,1010,'왕복 5km 더',22,BLUE),(3420,-1880,'효창동 끝, 왕복 4.3km',23,GREEN),(3220,-840,'새창고개',22,GREEN)],
       True:[(-3150,250,'한강',29,'#5E8493'),(-330,860,'홍제천',25,'#5E8493'),(980,1560,'연남동 끝',24),(-640,-40,'망원한강공원',24),(-2450,-420,'성산대교',21),(-1290,-1420,'양화대교',21),(600,-1880,'서강대교',21),(-3420,880,'난지캠핑장',25,BLUE)]}
def runmap(P):
    share=CFG['share']; W,H,fs=lay(P); x0,y1,k=(-4345,2170,.1455) if P else (-6900,3150,.158) if share else (-4425,2250,.1835)
    q=lambda p:((p[0]-x0)*k,(y1-p[1])*k); d=lambda ps:'M'+'L'.join('%.1f,%.1f'%q(p) for p in ps)
    area=lambda key,c,o=1:f'<path d="{"".join(d(p)+"Z" for p in DATA[key])}" fill="{c}" opacity="{o}"/>'
    line=lambda ps,c,w,x='':f'<path d="{"".join(d(p) for p in ps)}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"{x}/>'
    b=line(DATA['road'],'#FFFFFF',5 if P or share else 6)+area('park','#CFDFBD')+area('river',WATER)+area('isle','#C2D6AE')+area('bridge','#FFFDF6')+line(DATA['stream'],WATER,13 if P else 15)+area('path_park','#B7CFA0')
    if P: b=f'<clipPath id="up"><rect width="1000" height="612"/></clipPath><g clip-path="url(#up)">{b}</g>'   # 휴대폰: 위에는 지도, 아래에는 코스 셋
    if share: b+='<linearGradient id="fade" x1="0" y1="0" x2="1" y2="0"><stop offset=".40" stop-color="#F8F2E5"/><stop offset=".62" stop-color="#F8F2E5" stop-opacity="0"/></linearGradient><rect y="-10" width="1600" height="920" fill="url(#fade)"/>'
    w=DATA['way']; loop=w['숲길서쪽']+w['홍제천'][1:]+w['한강'][1:]+w['돌아오기'][1:]; f=1.0 if P or share else 1.12
    def dots(ps,c,s=1): return line([ps],CREAM,f'{17*f*s:.0f}')+line([ps],c,f'{9*f*s:.0f}',f' stroke-dasharray="0.1 {15*f*s:.0f}"')
    if not share: b+=dots(w['난지'],BLUE,.92)+dots(w['숲길동쪽'],GREEN,.92)
    b+=dots(loop,LINE); r=15*f
    for i,p in enumerate(DATA['km'],1):   # 1km마다 숫자
        x,y=q(p); b+=f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{CREAM}"/><circle cx="{x:.1f}" cy="{y:.1f}" r="{r-2.5:.1f}" fill="{LINE}"/><text x="{x:.1f}" y="{y:.1f}" dy=".36em" font-size="{17*f:.0f}" font-weight="800" fill="#FFFFFF" text-anchor="middle">{i}</text>'
    x,y=q(loop[0]); b+=f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{25*f:.0f}" fill="{CREAM}"/><circle cx="{x:.0f}" cy="{y:.0f}" r="{20*f:.0f}" fill="{INK}"/><path d="M{x-6*f:.1f},{y-10*f:.1f}L{x+11*f:.1f},{y:.1f}L{x-6*f:.1f},{y+10*f:.1f}Z" fill="{CREAM}"/>'
    if not share:
        for t,c in ((w['난지'][-1],BLUE),(w['숲길동쪽'][-1],GREEN)):
            x,y=q(t); b+=f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{17*f:.0f}" fill="{CREAM}"/><circle cx="{x:.0f}" cy="{y:.0f}" r="{12*f:.0f}" fill="{c}"/>'
    def name(x,y,t,size,c='#6B6259'):
        px,py=q((x,y)); return f'<text x="{px:.0f}" y="{py:.0f}" dy=".35em" font-size="{size*(1.12 if P else 1):.0f}" font-weight="650" fill="{c}" stroke="#FFFDF6" stroke-width="7" stroke-linejoin="round" paint-order="stroke" text-anchor="middle">{t}</text>'
    if share: b+=name(-800,900,'홍제천',27,'#5E8493')+name(870,1330,'연남동',27)+name(-250,-60,'망원한강공원',27)+name(-250,-1750,'한강',32,'#5E8493')
    else: b+=''.join(name(*a) for a in NAMES[P])
    return b,q,W,H,fs
def course(P):
    b,q,W,H,fs=runmap(P)
    if P:
        y=648
        for t,u in (('숲길 왕복 6.5km','대흥역 앞에서 연남동 끝까지'),('마포 한 바퀴 12.7km','숲길, 홍제천, 한강을 이어서'),('한 바퀴에 난지까지 약 18km','하프마라톤을 앞두고')): b+=card(60,y,880,u,t,fs=fs); y+=178
        return b,{'bg':'#F8F2E5'}
    x,y=q((2196,-645)); t=('출발과 도착','대흥역 앞 숲길')
    if CFG['share']:   # 공유 그림의 왼쪽 아래: 숲길을 달리는 사람
        R=random.Random(5); b+='<path d="M-40,812C140,784 330,784 470,812C580,834 660,868 740,930L-40,930Z" fill="#CFDFBD"/>'+scatter(meta,70,520,lambda x:806,8,190,280,['#7E9F70','#6F9164','#8FAE7E'],R)
        b+=man(330,852,.40,near=(-22,-88),far=(52,-14),torso=9,arm=(-42,48),arm2=(34,112),look='d',pitch=38)[0]
        b+=card(1190,770,cardw('숲길, 홍제천, 한강','한 바퀴 12.7km',fs),'숲길, 홍제천, 한강','한 바퀴 12.7km',fs=fs); return f'<g transform="translate(0 -30)">{b}</g>',{'bg':'#F8F2E5'}
    b+=card(round(x+34),round(y-150),cardw(*t,fs),*t,fs=fs); t=('숲길, 홍제천, 한강을 이어서','마포 한 바퀴 12.7km'); b+=card(1150,60,cardw(*t,fs),*t,fs=fs)
    return b,{'bg':'#F8F2E5'}
JOBS={'runcourse':(course,['마포 러닝코스,','숲길에서 한강까지 한 바퀴'])}
