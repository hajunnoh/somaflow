"""오시는 길의 약도. 길과 건물 자리는 studio_map.json(공개 지도 자료)에서 읽고, 걷는 길과 이름표는 여기서 고친다.
좌표는 스튜디오를 (0, 0)으로 둔 미터 단위이고 북쪽이 위다. 카드 안에 작게 보이므로 글자는 크게, 이름표는 적게 둔다"""
import json, math, os, random
from art import CREAM, INK, LINE, SAGE, card, cardw, round_, tw
DATA=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'studio_map.json'),encoding='utf-8'))
WALK=[(-129,188),(-92,167),(-6,118),(8,84),(30,46),(33,18),(29,3),(10,10)]   # 대흥역에서: 백범로 → 백범로20길 → 경의선숲길
CAR=[(188,-146),(172,-172),(152,-161),(104,-122),(48,-71),(-2,-35),(6,-24),(30,-17),(31,-4)]   # 삼부골든타워에서: 독막로 → 백범로20길
STATION,STUDIO,PARKING=(-129,197),(2,2),(202,-138)
GOLD='#A8862B'; BROWN='#8B6B4C'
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
    W,H,x0,y1,k,f=(1000,1110,-226,284,2.08,1.12) if P else (1410,940,-304,278,2.04,1)
    q=lambda x,y:((x-x0)*k,(y1-y)*k); d=lambda ps:'M'+'L'.join('%.0f,%.0f'%q(*p) for p in ps); R=random.Random(4)
    area=lambda key,fill,more='':f'<path d="{"".join(d(p)+"Z" for p in DATA[key])}" fill="{fill}" fill-rule="evenodd"{more}/>'
    line=lambda key,c,w:f'<path d="{"".join(d(p) for p in DATA[key])}" fill="none" stroke="{c}" stroke-width="{w*k:.0f}" stroke-linecap="round" stroke-linejoin="round"/>'
    b=f'<rect width="{W}" height="{H}" fill="#F8F2E5"/>'+area('blocks','#EEE4CF')+area('park','#C9DBB6')+line('path','#E6EDD3',5)+line('minor','#FFFFFF',5.4)+area('big','#FFFFFF',' stroke="#E6D9BF" stroke-width="2"')
    def name(x,y,t,fs,a=0,c='#7A6A4F'):   # 길 이름
        px,py=q(x,y); return f'<text x="{px:.0f}" y="{py:.0f}" dy=".35em" font-size="{fs*f:.0f}" font-weight="600" fill="{c}" stroke="#FFFDF6" stroke-width="{7*f:.0f}" stroke-linejoin="round" paint-order="stroke" text-anchor="middle" transform="rotate({a} {px:.0f} {py:.0f})">{t}</text>'
    # 숲길의 나무: 걷는 길과 이름 자리는 비운다
    title,lane=[(112,-22),(206,-72)],[(-82,64),(-6,64)]; trees=[]
    for _ in range(4000):
        p=(R.uniform(-330,360),R.uniform(-240,260))
        if any(inside(p,r) for r in DATA['park']) and far(p,WALK)>12 and far(p,title)>16 and far(p,lane)>16 and all(far(p,l)>5 for l in DATA['path']+DATA['minor']) and all(math.hypot(p[0]-t[0],p[1]-t[1])>13 for t in trees): trees.append(p)
    b+=''.join(round_(*q(*p),R.uniform(34,44)*f,R.choice(SAGE)) for p in sorted(trees,key=lambda p:-p[1]))
    way=lambda pts,c:f'<path d="{d(pts)}" fill="none" stroke="{CREAM}" stroke-width="{24*f:.0f}" stroke-linecap="round" stroke-linejoin="round"/><path d="{d(pts)}" fill="none" stroke="{c}" stroke-width="{12*f:.0f}" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="0.1 {21*f:.0f}"/>'
    b+=way(CAR,BROWN)+way(WALK,LINE)
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="Pretendard Variable, Pretendard">{b}{labels(P,q,f,name)}</svg>',W,H
def labels(P,q,f,name):
    fs=(round(33*f),round(45*f)); h=fs[0]*1.28+fs[1]*1.22+36; o=''
    o+=name(118,71,'백범로',36,28)+name(*((-203,165) if P else (-256,78)),'대흥로',36,-55)+name(-150,40,'독막로',36,21)
    o+=name(159,-44,'경의선숲길',40,28,'#3F6B3C')+name(-41,75,'백범로20길',33)+name(*((202,25) if P else (286,-21)),'공덕역 방면 →',33,29,'#A08C69')
    # 역
    x,y=q(*STATION); r=30*f; o+=f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r+7:.0f}" fill="{CREAM}"/><circle cx="{x:.0f}" cy="{y:.0f}" r="{r:.0f}" fill="{LINE}"/><text x="{x:.0f}" y="{y:.0f}" dy=".36em" font-size="{38*f:.0f}" font-weight="800" fill="#FFFFFF" text-anchor="middle">6</text>'
    t=('3번 출구에서 약 300m','대흥역'); w=cardw(*t,fs); o+=card(round(x+48*f),round(y-h-12*f),w,*t,fs=fs)
    # 주차장
    x,y=q(*PARKING); r=27*f; o+=f'<rect x="{x-r-6:.0f}" y="{y-r-6:.0f}" width="{2*r+12:.0f}" height="{2*r+12:.0f}" rx="18" fill="{CREAM}"/><rect x="{x-r:.0f}" y="{y-r:.0f}" width="{2*r:.0f}" height="{2*r:.0f}" rx="13" fill="{BROWN}"/><text x="{x:.0f}" y="{y:.0f}" dy=".36em" font-size="{38*f:.0f}" font-weight="800" fill="#FFFFFF" text-anchor="middle">P</text>'
    t=('삼부골든타워','주차 2시간'); w=cardw(*t,fs); cx,cy=(x-w+58,y+74) if P else (x+48,y-h/2); o+=card(round(cx),round(cy),w,*t,fs=fs)
    # 스튜디오
    x,y=q(*STUDIO); t=('상수라이크 4층','소마플로우'); w=cardw(*t,fs); cx,cy=x-w-66*f,y+74*f
    o+=f'<path d="M{cx+w-60:.0f},{cy+20:.0f}L{x:.0f},{y:.0f}" stroke="{INK}" stroke-width="{7*f:.0f}" stroke-linecap="round"/>'
    o+=f'<g filter="url(#sh2)"><rect x="{cx:.0f}" y="{cy:.0f}" width="{w}" height="{h:.0f}" rx="20" fill="{INK}"/></g><text x="{cx+27:.0f}" y="{cy+18+fs[0]*.95:.0f}" font-size="{fs[0]}" font-weight="600" fill="#E3C878">{t[0]}</text><text x="{cx+26:.0f}" y="{cy+18+fs[0]*1.28+fs[1]*.98:.0f}" font-size="{fs[1]}" font-weight="700" fill="#FFFFFF" letter-spacing="-0.5">{t[1]}</text>'
    r=25*f; o+=f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r+7:.0f}" fill="{CREAM}"/><circle cx="{x:.0f}" cy="{y:.0f}" r="{r:.0f}" fill="{INK}"/><circle cx="{x-7*f:.0f}" cy="{y:.0f}" r="{10*f:.0f}" fill="none" stroke="#E3C878" stroke-width="{3.4*f:.1f}"/><circle cx="{x+7*f:.0f}" cy="{y:.0f}" r="{10*f:.0f}" fill="none" stroke="#E3C878" stroke-width="{3.4*f:.1f}"/>'
    sh='<filter id="{}" x="-20%" y="-30%" width="140%" height="170%"><feDropShadow dx="0" dy="6" stdDeviation="9" flood-color="#5A4520" flood-opacity=".22"/></filter>'
    return '<defs>'+sh.format('sh')+sh.format('sh2')+'</defs>'+o
