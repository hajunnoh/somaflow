"""오시는 길의 약도. 대흥역 3번 출구와 공덕역 1번 출구, 주차장에서 걸어오는 길을 한 그림에 담는다.
길과 건물 자리는 studio_map.json(공개 지도 자료)에서 읽고, 걷는 길과 이름표는 여기서 고친다.
좌표는 스튜디오를 (0, 0)으로 둔 미터 단위이고 북쪽이 위다. 카드 안에 작게 보이므로 글자는 크게, 이름표는 적게 둔다"""
import json, math, os, random
from art import CREAM, INK, LINE, SAGE, card, cardw, round_, tw
DATA=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'studio_map.json'),encoding='utf-8'))
DAEHEUNG=[(-138,188),(-92,165),(-6,117),(8,84),(30,46),(33,18),(29,3),(10,10)]   # 대흥역 3번 출구에서: 백범로 → 백범로20길 → 경의선숲길
GONGDEOK=[(588,-222),(541,-196),(438,-139),(326,-77),(300,-103),(287,-129),(266,-122),(200,-82),(160,-58),(100,-28),(44,-3),(29,3)]   # 공덕역 1번 출구에서: 백범로 → 백범로28길 → 경의선숲길
EXIT3,EXIT1,STUDIO=(-147,193),(596,-227),(2,2)
PARKING={False:(200,-136),True:(182,-155)}   # 삼부골든타워. 휴대폰 그림에서는 걷는 길과 겹치지 않게 건물 왼쪽에 둔다
def car(P,o):   # 삼부골든타워에서: 건물 북쪽 → 경의선숲길. 공덕역에서 오는 길과 나란하도록 남쪽으로 o(m)만큼 비켜 그린다
    x,y=PARKING[P]; return [(x,y),(200-.52*o-(0 if not P else 6),-82-.86*o)]+[(a-.45*o,b-.89*o) for a,b in ((160,-58),(100,-28),(44,-3))]+[(33-.45*o,2-.89*o)]
WIDE={'마포대로':17,'백범로':14,'만리재로':11,'독막로':14,'대흥로':17,'새창로':15}   # 찻길의 폭(m)
BLUE='#2A5DA6'; GREEN='#3F6B3C'
# 길 이름: x, y, 글, 글자 크기, 기울기, 나무를 비울 폭의 절반(m), 색
ROADS={False:[(200,11,'백범로',35,29,45),(98,-78,'경의선숲길',38,28,60,GREEN),(-60,73,'백범로20길',32,0,62),(369,-155,'백범로28길',32,0,62),(-122,2,'독막로',32,21,40)],
       True:[(212,4,'백범로',33,29,55),(82,-76,'경의선숲길',31,28,75,GREEN),(-88,78,'백범로20길',28,0,75),(369,-163,'백범로28길',27,0,75)]}
def inside(p,ring):
    x,y=p; c=False
    for i in range(len(ring)):
        (x1,y1),(x2,y2)=ring[i-1],ring[i]
        if (y1>y)!=(y2>y) and x<(x2-x1)*(y-y1)/(y2-y1)+x1: c=not c
    return c
def far(p,line):   # 점에서 꺾은선까지의 거리
    m=1e9
    for (x1,y1),(x2,y2) in zip(line,line[1:]):
        dx,dy=x2-x1,y2-y1; t=max(0,min(1,((p[0]-x1)*dx+(p[1]-y1)*dy)/(dx*dx+dy*dy))); m=min(m,math.hypot(p[0]-x1-t*dx,p[1]-y1-t*dy))
    return m
def scene(P):
    # 그림 크기, 왼쪽 위 모서리(m), 배율, 글자 배율
    W,H,x0,y1,k,f=(1000,1040,-198,352,1.17,1.26) if P else (1410,1000,-228,297,1.6,1.08)
    q=lambda x,y:((x-x0)*k,(y1-y)*k); d=lambda ps:'M'+'L'.join('%.0f,%.0f'%q(*p) for p in ps); R=random.Random(7)
    area=lambda key,fill:f'<path d="{"".join(d(p)+"Z" for p in DATA[key])}" fill="{fill}" fill-rule="nonzero"/>'
    line=lambda ps,c,w:f'<path d="{"".join(d(p) for p in ps)}" fill="none" stroke="{c}" stroke-width="{w:.1f}" stroke-linecap="round" stroke-linejoin="round"/>'
    big=[(WIDE.get(r['n'],7),r['p']) for r in DATA['big']]
    b=f'<rect width="{W}" height="{H}" fill="#F8F2E5"/>'+area('blocks','#EEE4CF')+area('park','#C9DBB6')+line(DATA['path'],'#E6EDD3',5*k)+line(DATA['minor'],'#FFFFFF',5.4*k)
    for w in sorted({w for w,_ in big}): b+=line([p for v,p in big if v==w],'#E6D9BF',w*k+4)
    for w in sorted({w for w,_ in big}): b+=line([p for v,p in big if v==w],'#FFFFFF',w*k)
    def name(x,y,t,fs,a=0,c='#7A6A4F'):   # 길 이름
        px,py=q(x,y); return f'<text x="{px:.0f}" y="{py:.0f}" dy=".35em" font-size="{fs*f:.0f}" font-weight="600" fill="{c}" stroke="#FFFDF6" stroke-width="{7*f:.0f}" stroke-linejoin="round" paint-order="stroke" text-anchor="middle" transform="rotate({a} {px:.0f} {py:.0f})">{t}</text>'
    CAR=car(P,19*f/k); ways=[DAEHEUNG,GONGDEOK,CAR]; trees=[]
    words=[[(x-w,y+w*.55),(x+w,y-w*.55)] if a else [(x-w,y),(x+w,y)] for x,y,_,_,a,w,*_ in ROADS[P]]
    up,wide=23*f/k,11*f/k   # 나무 잎이 밑동보다 얼마나 위에 있고 얼마나 넓은지(m)
    for _ in range(5000):   # 숲길의 나무: 걷는 길과 이름, 이름표 자리는 비운다
        p=(R.uniform(x0,x0+W/k),R.uniform(y1-H/k,y1)); leaf=(p[0],p[1]+up)
        if any(inside(p,r) for r in DATA['park']) and p[0]<480 and all(far(p,w)>11 and far(leaf,w)>wide+13*f/k for w in ways) and all(far(leaf,w)>wide+17*f/k for w in words) and all(far(p,l)>5 for l in DATA['path']+DATA['minor']) and all(math.hypot(p[0]-t[0],p[1]-t[1])>1.7*wide+4 for t in trees): trees.append(p)
    b+=''.join(round_(*q(*p),R.uniform(34,44)*f,R.choice(SAGE)) for p in sorted(trees,key=lambda p:-p[1]))
    way=lambda pts,c,s=1:f'<path d="{d(pts)}" fill="none" stroke="{CREAM}" stroke-width="{24*f*s:.0f}" stroke-linecap="round" stroke-linejoin="round"/><path d="{d(pts)}" fill="none" stroke="{c}" stroke-width="{12*f*s:.0f}" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="0.1 {20*f*s:.0f}"/>'
    b+=way(CAR,BLUE,.78)+way(GONGDEOK,LINE)+way(DAEHEUNG,LINE)
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="Pretendard Variable, Pretendard">{b}{labels(P,q,f,name)}</svg>',W,H
def labels(P,q,f,name):
    fs=(round(33*f),round(46*f)); h=fs[0]*1.28+fs[1]*1.22+36; o=''
    for x,y,t,size,a,_,*c in ROADS[P]: o+=name(x,y,t,size,a,*c)
    def stop(p,n,t,at):   # 역의 출구와 이름표
        x,y=q(*p); r=30*f; w=cardw(*t,fs); cx,cy=at(x,y,w)
        return f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r+7:.0f}" fill="{CREAM}"/><circle cx="{x:.0f}" cy="{y:.0f}" r="{r:.0f}" fill="{LINE}"/><text x="{x:.0f}" y="{y:.0f}" dy=".36em" font-size="{38*f:.0f}" font-weight="800" fill="#FFFFFF" text-anchor="middle">{n}</text>'+card(round(cx),round(cy),w,*t,fs=fs)
    o+=stop(EXIT3,3,('3번 출구에서 걸어서 5분','대흥역'),lambda x,y,w:(x+48*f,y-h-10*f))
    o+=stop(EXIT1,1,('1번 출구에서 걸어서 10분','공덕역'),lambda x,y,w:(x-w+40*f,y+146*f) if P else (x-w-50*f,y+4*f))
    # 주차장: 도로 표지판처럼 파란 P와 파란 이름표를 붙여 그려, 한눈에 주차장으로 보이게 한다
    x,y=q(*PARKING[P]); r=36*f; t=('삼부골든타워 오피스텔','주차장 2시간 지원','숲길로 240m, 걸어서 4분'); a,b=round(31*f),round(43*f)
    cw=round(max(tw(t[0],a),tw(t[1],b),tw(t[2],a))+60); ch=a*2.62+b*1.3+32; cx,cy=(348,y+r+2*f) if P else (x-cw*.72,y+r-6*f)
    o+=f'<g filter="url(#sh2)"><rect x="{cx:.0f}" y="{cy:.0f}" width="{cw}" height="{ch:.0f}" rx="20" fill="{BLUE}"/></g>'
    for v,z,wt,c,dy in ((t[0],a,600,'#DCE8F8',a*.98),(t[1],b,800,'#FFFFFF',a*1.3+b*1.0),(t[2],a,600,'#DCE8F8',a*1.3+b*1.3+a*.98)):
        o+=f'<text x="{cx+28:.0f}" y="{cy+18+dy:.0f}" font-size="{z}" font-weight="{wt}" fill="{c}" letter-spacing="-0.3">{v}</text>'
    o+=f'<rect x="{x-r-7:.0f}" y="{y-r-7:.0f}" width="{2*r+14:.0f}" height="{2*r+14:.0f}" rx="{19*f:.0f}" fill="#FFFFFF"/><rect x="{x-r:.0f}" y="{y-r:.0f}" width="{2*r:.0f}" height="{2*r:.0f}" rx="{14*f:.0f}" fill="{BLUE}"/><text x="{x:.0f}" y="{y:.0f}" dy=".36em" font-size="{54*f:.0f}" font-weight="800" fill="#FFFFFF" text-anchor="middle">P</text>'
    # 스튜디오
    x,y=q(*STUDIO); t=('상수라이크 4층','소마플로우'); w=cardw(*t,fs); cx,cy=(18,y+118*f) if P else (x-w-58*f,y+64*f)
    o+=f'<path d="M{cx+w-(110 if P else 60):.0f},{cy+20:.0f}L{x:.0f},{y:.0f}" stroke="{INK}" stroke-width="{7*f:.0f}" stroke-linecap="round"/>'
    o+=f'<g filter="url(#sh2)"><rect x="{cx:.0f}" y="{cy:.0f}" width="{w}" height="{h:.0f}" rx="20" fill="{INK}"/></g><text x="{cx+27:.0f}" y="{cy+18+fs[0]*.95:.0f}" font-size="{fs[0]}" font-weight="600" fill="#E3C878">{t[0]}</text><text x="{cx+26:.0f}" y="{cy+18+fs[0]*1.28+fs[1]*.98:.0f}" font-size="{fs[1]}" font-weight="700" fill="#FFFFFF" letter-spacing="-0.5">{t[1]}</text>'
    r=27*f; o+=f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r+7:.0f}" fill="{CREAM}"/><circle cx="{x:.0f}" cy="{y:.0f}" r="{r:.0f}" fill="{INK}"/><circle cx="{x-7*f:.0f}" cy="{y:.0f}" r="{10*f:.0f}" fill="none" stroke="#E3C878" stroke-width="{3.4*f:.1f}"/><circle cx="{x+7*f:.0f}" cy="{y:.0f}" r="{10*f:.0f}" fill="none" stroke="#E3C878" stroke-width="{3.4*f:.1f}"/>'
    sh='<filter id="{}" x="-20%" y="-30%" width="140%" height="170%"><feDropShadow dx="0" dy="6" stdDeviation="9" flood-color="#5A4520" flood-opacity=".22"/></filter>'
    return '<defs>'+sh.format('sh')+sh.format('sh2')+'</defs>'+o
