"""오시는 길의 약도 2: 공덕역 1번 출구에서 걸어오는 길. 길과 건물 자리는 gongdeok_map.json(공개 지도 자료)에서 읽는다.
좌표와 색, 이름표 모양은 studio_map.py와 같다(스튜디오가 (0, 0), 단위는 m, 북쪽이 위)"""
import json, math, os, random
from art import CREAM, INK, LINE, SAGE, card, cardw, round_
from studio_map import far, inside
DATA=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'gongdeok_map.json'),encoding='utf-8'))
# 공덕역 1번 출구에서: 백범로 → 백범로28길 → 경의선숲길 → 스튜디오
WALK=[(594,-226),(541,-195),(438,-138),(326,-76),(300,-103),(287,-129),(266,-122),(200,-82),(160,-58),(100,-28),(42,1),(30,3),(10,10)]
EXIT,STUDIO=(600,-232),(2,2)
WIDE={'마포대로':17,'백범로':12,'만리재로':11,'독막로':15,'대흥로':17,'새창로':15}
def scene(P):
    W,H,x0,y1,k,f=(1000,920,-92,205,1.36,1.16) if P else (1600,860,-150,132,1.92,1)
    q=lambda x,y:((x-x0)*k,(y1-y)*k); d=lambda ps:'M'+'L'.join('%.0f,%.0f'%q(*p) for p in ps); R=random.Random(7)
    area=lambda key,fill:f'<path d="{"".join(d(p)+"Z" for p in DATA[key])}" fill="{fill}" fill-rule="nonzero"/>'
    line=lambda ps,c,w:f'<path d="{"".join(d(p) for p in ps)}" fill="none" stroke="{c}" stroke-width="{w:.1f}" stroke-linecap="round" stroke-linejoin="round"/>'
    big=[(WIDE.get(r['n'],7),r['p']) for r in DATA['big']]
    b=f'<rect width="{W}" height="{H}" fill="#F8F2E5"/>'+area('blocks','#EEE4CF')+area('park','#C9DBB6')+line(DATA['path'],'#E6EDD3',5*k)+line(DATA['minor'],'#FFFFFF',5.4*k)
    for w in sorted({w for w,_ in big}): b+=line([p for v,p in big if v==w],'#E6D9BF',w*k+4)
    for w in sorted({w for w,_ in big}): b+=line([p for v,p in big if v==w],'#FFFFFF',w*k)
    def name(x,y,t,fs,a=0,c='#7A6A4F'):
        px,py=q(x,y); return f'<text x="{px:.0f}" y="{py:.0f}" dy=".35em" font-size="{fs*f:.0f}" font-weight="600" fill="{c}" stroke="#FFFDF6" stroke-width="{7*f:.0f}" stroke-linejoin="round" paint-order="stroke" text-anchor="middle" transform="rotate({a} {px:.0f} {py:.0f})">{t}</text>'
    title,lane=([(180,-118),(320,-190)],[(330,-166),(445,-166)]) if P else ([(75,-40),(235,-128)],[(306,-133),(386,-133)]); trees=[]
    for _ in range(4000):
        p=(R.uniform(-150,440),R.uniform(-240,130))
        if any(inside(p,r) for r in DATA['park']) and far(p,WALK)>11 and far(p,title)>15 and far(p,lane)>16 and all(far(p,l)>5 for l in DATA['path']+DATA['minor']) and all(math.hypot(p[0]-t[0],p[1]-t[1])>15 for t in trees): trees.append(p)
    b+=''.join(round_(*q(*p),R.uniform(34,44)*f,R.choice(SAGE)) for p in sorted(trees,key=lambda p:-p[1]))
    way=lambda pts,c:f'<path d="{d(pts)}" fill="none" stroke="{CREAM}" stroke-width="{24*f:.0f}" stroke-linecap="round" stroke-linejoin="round"/><path d="{d(pts)}" fill="none" stroke="{c}" stroke-width="{12*f:.0f}" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="0.1 {21*f:.0f}"/>'
    b+=way(WALK,LINE)
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="Pretendard Variable, Pretendard">{b}{labels(P,q,f,name)}</svg>',W,H
def labels(P,q,f,name):
    fs=(round(33*f),round(45*f)); h=fs[0]*1.28+fs[1]*1.22+36; o=''
    o+=name(*((250,-15) if P else (212,2)),'백범로',36,29)+('' if P else name(668,-118,'마포대로',36,-66))
    o+=name(*((250,-153) if P else (155,-90)),'경의선숲길',40,28,'#3F6B3C')+name(*((387,-166) if P else (346,-133)),'백범로28길',33)
    # 역
    x,y=q(*EXIT); r=30*f; o+=f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r+7:.0f}" fill="{CREAM}"/><circle cx="{x:.0f}" cy="{y:.0f}" r="{r:.0f}" fill="{LINE}"/><text x="{x:.0f}" y="{y:.0f}" dy=".36em" font-size="{38*f:.0f}" font-weight="800" fill="#FFFFFF" text-anchor="middle">1</text>'
    t=('1번 출구에서 약 700m','공덕역'); w=cardw(*t,fs); cx,cy=(x-w+40*f,y+50*f) if P else (x-w-52,y+20); o+=card(round(cx),round(cy),w,*t,fs=fs)
    # 스튜디오
    x,y=q(*STUDIO); t=('상수라이크 4층','소마플로우'); w=cardw(*t,fs); cx,cy=(x-40*f,y+80*f) if P else (x-w*.5,y+78)
    o+=f'<path d="M{x+(30 if P else 0):.0f},{cy+20:.0f}L{x:.0f},{y:.0f}" stroke="{INK}" stroke-width="{7*f:.0f}" stroke-linecap="round"/>'
    o+=f'<g filter="url(#sh2)"><rect x="{cx:.0f}" y="{cy:.0f}" width="{w}" height="{h:.0f}" rx="20" fill="{INK}"/></g><text x="{cx+27:.0f}" y="{cy+18+fs[0]*.95:.0f}" font-size="{fs[0]}" font-weight="600" fill="#E3C878">{t[0]}</text><text x="{cx+26:.0f}" y="{cy+18+fs[0]*1.28+fs[1]*.98:.0f}" font-size="{fs[1]}" font-weight="700" fill="#FFFFFF" letter-spacing="-0.5">{t[1]}</text>'
    r=25*f; o+=f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r+7:.0f}" fill="{CREAM}"/><circle cx="{x:.0f}" cy="{y:.0f}" r="{r:.0f}" fill="{INK}"/><circle cx="{x-7*f:.0f}" cy="{y:.0f}" r="{10*f:.0f}" fill="none" stroke="#E3C878" stroke-width="{3.4*f:.1f}"/><circle cx="{x+7*f:.0f}" cy="{y:.0f}" r="{10*f:.0f}" fill="none" stroke="#E3C878" stroke-width="{3.4*f:.1f}"/>'
    sh='<filter id="{}" x="-20%" y="-30%" width="140%" height="170%"><feDropShadow dx="0" dy="6" stdDeviation="9" flood-color="#5A4520" flood-opacity=".22"/></filter>'
    return '<defs>'+sh.format('sh')+sh.format('sh2')+'</defs>'+o
