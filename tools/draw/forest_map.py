"""대흥역에서 6호선으로 가는 숲 그림지도. 가로(1600x900)와 세로(1000x1180) 두 장을 SVG로 그린다."""
import random, math, art
LINE='#C9762C'; INK='#2B2724'; SOFT='#6B6259'; CREAM='#FFFDF6'
def smooth(pts, close=''):
    d=f'M{pts[0][0]:.1f},{pts[0][1]:.1f}'
    for i in range(len(pts)-1):
        p0=pts[i-1] if i else pts[0]; p1,p2=pts[i],pts[i+1]; p3=pts[i+2] if i+2<len(pts) else p2
        c1=(p1[0]+(p2[0]-p0[0])/6,p1[1]+(p2[1]-p0[1])/6); c2=(p2[0]-(p3[0]-p1[0])/6,p2[1]-(p3[1]-p1[1])/6)
        d+=f'C{c1[0]:.1f},{c1[1]:.1f} {c2[0]:.1f},{c2[1]:.1f} {p2[0]:.1f},{p2[1]:.1f}'
    return d+close
def ridge(pts,W,H,fill): return f'<path d="{smooth(pts)}L{W+40},{H+40}L-40,{H+40}Z" fill="{fill}"/>'
def rocks(pts,W,H,fill,faces,idn):
    p=f'{smooth(pts)}L{W+40},{H+40}L-40,{H+40}Z'
    return (f'<clipPath id="{idn}"><path d="{p}"/></clipPath><path d="{p}" fill="{fill}"/><g clip-path="url(#{idn})">'
            +''.join(f'<path d="{f}" fill="#DCE5DA"/>' for f in faces)+'</g>')
def grass(x,y,s):
    o=''
    for k in (-2,-1,0,1,2):
        tx=x+k*s*.16+s*.10; ty=y-s*(1-.07*abs(k))
        o+=f'<path d="M{x+k*s*.05:.1f},{y:.1f}Q{x+k*s*.08:.1f},{y-s*.5:.1f} {tx:.1f},{ty:.1f}" fill="none" stroke="#C9B98A" stroke-width="2.6" stroke-linecap="round"/><ellipse cx="{tx:.1f}" cy="{ty:.1f}" rx="{s*.055:.1f}" ry="{s*.17:.1f}" fill="#F3EACB" transform="rotate({12+k*7} {tx:.1f} {ty:.1f})"/>'
    return o
def pill(x,y,w,t,fs):
    h=fs*1.75
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h:.0f}" rx="{h/2:.0f}" fill="{LINE}"/><text x="{x+w/2}" y="{y+h*.5+fs*.35:.1f}" font-size="{fs}" font-weight="600" fill="#FFFFFF" text-anchor="middle">{t}</text>'
def conifer(x,y,s,c='#5F7F62',trunk='#8B7355'):
    o=f'<rect x="{x-s*.05:.1f}" y="{y-s*.12:.1f}" width="{s*.1:.1f}" height="{s*.16:.1f}" fill="{trunk}"/>'
    for k,(w,t,b) in enumerate([(.30,.62,.08),(.24,.84,.36),(.17,1.0,.62)]):
        o+=f'<path d="M{x:.1f},{y-s*t:.1f}L{x+s*w:.1f},{y-s*b:.1f}Q{x:.1f},{y-s*b+s*.05:.1f} {x-s*w:.1f},{y-s*b:.1f}Z" fill="{c}"/>'
    return o
def meta(x,y,s,c='#6E8F63'):   # 메타세쿼이아: 길고 뾰족하다
    return (f'<rect x="{x-s*.03:.1f}" y="{y-s*.14:.1f}" width="{s*.06:.1f}" height="{s*.16:.1f}" fill="#8B6B4C"/>'
            f'<path d="M{x:.1f},{y-s:.1f}Q{x+s*.17:.1f},{y-s*.36:.1f} {x+s*.13:.1f},{y-s*.1:.1f}Q{x:.1f},{y-s*.04:.1f} {x-s*.13:.1f},{y-s*.1:.1f}Q{x-s*.17:.1f},{y-s*.36:.1f} {x:.1f},{y-s:.1f}Z" fill="{c}"/>')
def round_(x,y,s,c='#8FAE7E'):
    return (f'<rect x="{x-s*.04:.1f}" y="{y-s*.34:.1f}" width="{s*.08:.1f}" height="{s*.36:.1f}" fill="#8B7355"/>'
            f'<ellipse cx="{x:.1f}" cy="{y-s*.62:.1f}" rx="{s*.27:.1f}" ry="{s*.36:.1f}" fill="{c}"/>')
def building(x,y,w,h,c='#E4D9C2'):
    o=f'<rect x="{x}" y="{y-h}" width="{w}" height="{h}" rx="5" fill="{c}"/>'
    cols=max(2,int(w//26)); rows=max(2,int(h//30)); gx=w/(cols+.6)
    for r in range(rows):
        for k in range(cols): o+=f'<rect x="{x+gx*(k+.45):.1f}" y="{y-h+16+r*28:.1f}" width="{gx*.5:.1f}" height="12" rx="2" fill="#FFFDF6" opacity=".85"/>'
    return o
def turbine(x,y,s):
    o=f'<path d="M{x-2.5},{y}L{x-1.5},{y-s}L{x+1.5},{y-s}L{x+2.5},{y}Z" fill="#FFFFFF"/>'
    for a in (90,210,330):
        r=math.radians(a); o+=f'<line x1="{x}" y1="{y-s}" x2="{x+math.cos(r)*s*.42:.1f}" y2="{y-s-math.sin(r)*s*.42:.1f}" stroke="#FFFFFF" stroke-width="4" stroke-linecap="round"/>'
    return o
def stop(x,y,start=False):
    if start: return f'<circle cx="{x}" cy="{y}" r="25" fill="{CREAM}"/><circle cx="{x}" cy="{y}" r="19" fill="{LINE}"/><circle cx="{x}" cy="{y}" r="7" fill="{CREAM}"/>'
    return f'<circle cx="{x}" cy="{y}" r="22" fill="{LINE}"/><circle cx="{x}" cy="{y}" r="12" fill="{CREAM}"/>'
def card(x,y,w,a,b,fs=(30,46)):
    h=fs[0]*1.28+fs[1]*1.22+36
    return (f'<g filter="url(#sh)"><rect x="{x}" y="{y}" width="{w}" height="{h:.0f}" rx="20" fill="{CREAM}"/></g>'
            f'<text x="{x+26}" y="{y+18+fs[0]*.95:.1f}" font-size="{fs[0]}" font-weight="600" fill="#9A5A1E">{a}</text>'
            f'<text x="{x+26}" y="{y+18+fs[0]*1.28+fs[1]*.98:.1f}" font-size="{fs[1]}" font-weight="700" fill="{INK}" letter-spacing="-0.5">{b}</text>')
DEFS=f'''<defs><linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#E9EFE6"/><stop offset=".55" stop-color="#F8F5EA"/><stop offset="1" stop-color="#FBF7EC"/></linearGradient>
<filter id="sh" x="-20%" y="-30%" width="140%" height="170%"><feDropShadow dx="0" dy="6" stdDeviation="9" flood-color="#5A4520" flood-opacity=".18"/></filter></defs>'''
def wrap(W,H,body): return f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="Pretendard Variable, Pretendard">{DEFS}<rect width="{W}" height="{H}" fill="url(#sky)"/>{body}</svg>'
def rail(pts): 
    d=smooth(pts); return f'<path d="{d}" fill="none" stroke="{CREAM}" stroke-width="26" stroke-linecap="round" stroke-linejoin="round"/><path d="{d}" fill="none" stroke="{LINE}" stroke-width="14" stroke-linecap="round" stroke-linejoin="round"/>'
T=[('대흥역 · 걸어서','경의선숲길'),('마포구청역 · 5정거장','성미산'),('월드컵경기장역 · 6정거장','하늘공원 숲길'),('증산역 · 8정거장','봉산 편백숲'),('불광역 · 12정거장','북한산 둘레길')]
def scatter(fn,x0,x1,yf,n,s0,s1,cols,rnd):
    xs=sorted(rnd.uniform(x0,x1) for _ in range(n)); items=[(yf(x)+rnd.uniform(0,10),x) for x in xs]
    return ''.join(fn(x,y,rnd.uniform(s0,s1),rnd.choice(cols)) for y,x in sorted(items))

def landscape():
    W,H=1600,900; r=random.Random(7); b=''
    b+='<circle cx="1180" cy="150" r="66" fill="#F2DDA0" opacity=".9"/>'
    # 북한산: 바위 봉우리
    b+=rocks([(-40,470),(300,430),(620,400),(860,330),(1010,250),(1090,205),(1150,235),(1210,150),(1262,118),(1310,165),(1370,110),(1425,92),(1480,150),(1560,215),(1640,240)],W,H,'#C3D0C0',['M1262,90Q1330,130 1322,214Q1296,240 1276,200Q1252,226 1240,186Q1236,130 1262,90Z','M1425,60Q1500,120 1506,214Q1478,244 1452,196Q1426,232 1404,190Q1392,110 1425,60Z','M1090,190Q1128,214 1128,262Q1104,276 1092,250Q1074,262 1070,236Z'],'c1')
    b+=ridge([(-40,560),(260,520),(560,500),(800,430),(1000,372),(1180,330),(1330,290),(1470,280),(1640,300)],W,H,'#AFC2A8')
    b+=scatter(conifer,1180,1590,lambda x:330-(x-1180)*.09,15,52,84,['#7F9C7B','#8AA784','#76936F'],r)
    # 봉산
    b+=ridge([(-40,640),(300,610),(620,590),(860,520),(1010,455),(1130,430),(1290,470),(1450,520),(1640,540)],W,H,'#93AD8C')
    b+=scatter(conifer,930,1290,lambda x:478+abs(x-1120)*.12,17,66,104,['#54745A','#5F7F62','#668868'],r)
    # 하늘공원: 위가 평평하다
    b+=ridge([(-40,720),(420,700),(600,640),(680,575),(740,556),(960,552),(1040,600),(1180,660),(1400,650),(1640,640)],W,H,'#A9BF93')
    b+=''.join(grass(x,558+(k%2)*5,40+(k*13)%14) for k,x in enumerate(range(872,1000,24)))
    b+=''.join(meta(x,612+(i%2)*6,92+(i*17)%22) for i,x in enumerate(range(1010,1200,30)))
    # 성미산
    b+=ridge([(-40,760),(300,745),(420,690),(520,662),(630,690),(740,730),(1000,740),(1300,735),(1640,720)],W,H,'#BDCDA2')
    b+=scatter(round_,420,640,lambda x:690+abs(x-525)*.15,8,56,82,['#8FAE7E','#7E9F70','#A1BC8C'],r)
    # 도시와 숲길
    b+=ridge([(-40,812),(300,806),(700,800),(1100,806),(1640,798)],W,H,'#EADFC6')
    for x,w,h in [(18,64,150),(92,52,112),(300,62,128),(372,50,92),(440,44,64)]: b+=building(x,816,w,h)
    b+=f'<path d="{smooth([(-40,850),(300,842),(800,852),(1200,842),(1640,850)])}L1640,940L-40,940Z" fill="#B9CB9B"/>'
    b+=''.join(round_(x,868,s,c) for x,s,c in [(560,70,'#8FAE7E'),(640,60,'#A1BC8C'),(1000,72,'#8FAE7E'),(1080,62,'#7E9F70'),(1160,70,'#A1BC8C'),(1300,84,'#7E9F70'),(1385,68,'#A1BC8C'),(1470,90,'#8FAE7E'),(1552,72,'#7E9F70')])
    st=[(205,776),(520,628),(800,520),(1095,386),(1400,262)]
    b+=rail([(205,776),(330,730),(520,628),(660,585),(800,520),(950,470),(1095,386),(1240,330),(1400,262)])
    b+=''.join(stop(*p,start=(i==0)) for i,p in enumerate(st))
    f=(29,40)
    pos=[(40,612,216),(244,462,260),(826,606,304),(868,236,224),(1290,346,256)]
    b+=''.join(card(x,y,art.cardw(*T[i],f),*T[i],fs=f) for i,(x,y,w) in enumerate(pos))
    b+=pill(262,790,188,'6호선 응암 방면',23)
    return wrap(W,H,b)

def portrait():
    W,H=1000,1200; r=random.Random(11); b=''
    b+='<circle cx="800" cy="120" r="60" fill="#F2DDA0" opacity=".9"/>'
    b+=rocks([(-40,300),(60,250),(130,170),(180,122),(230,96),(276,146),(320,112),(368,84),(420,150),(480,215),(640,276),(840,262),(1040,300)],W,H,'#C3D0C0',['M230,66Q296,112 292,196Q266,222 246,184Q222,208 208,170Q202,106 230,66Z','M368,54Q438,112 442,206Q414,236 390,190Q364,224 344,182Q334,104 368,54Z'],'c2')
    b+=ridge([(-40,350),(150,318),(360,300),(560,330),(760,372),(1040,350)],W,H,'#AFC2A8')
    b+=scatter(conifer,10,250,lambda x:352-(x)*.06,10,60,92,['#7F9C7B','#8AA784','#76936F'],r)
    b+=ridge([(-40,520),(200,500),(430,470),(600,420),(740,392),(880,408),(1040,440)],W,H,'#93AD8C')
    b+=scatter(conifer,770,1000,lambda x:470+(x-770)*.05,12,78,120,['#54745A','#5F7F62','#668868'],r)
    b+=ridge([(-40,622),(60,600),(130,590),(330,588),(420,630),(560,690),(760,700),(1040,680)],W,H,'#A9BF93')
    b+=''.join(grass(x,598+(k%2)*6,58+(k*17)%18) for k,x in enumerate(range(36,250,40)))
    b+=''.join(meta(x,752+(i%2)*8,120+(i*23)%30) for i,x in enumerate(range(28,235,41)))
    b+=ridge([(-40,820),(220,830),(480,820),(640,772),(780,742),(900,766),(1040,800)],W,H,'#BDCDA2')
    b+=scatter(round_,800,985,lambda x:868,7,86,118,['#8FAE7E','#7E9F70','#A1BC8C'],r)
    b+=ridge([(-40,1010),(300,1000),(700,1006),(1040,996)],W,H,'#EADFC6')
    for x,w,h in [(20,80,150),(112,62,108),(640,70,96),(724,86,150),(824,64,112),(900,84,172)]: b+=building(x,1040,w,h)
    b+=f'<path d="{smooth([(-40,1086),(260,1072),(620,1090),(1040,1074)])}L1040,1220L-40,1220Z" fill="#B9CB9B"/>'
    b+=''.join(round_(x,1128,s,c) for x,s,c in [(640,104,'#8FAE7E'),(740,86,'#A1BC8C'),(850,108,'#7E9F70'),(946,90,'#8FAE7E')])
    st=[(236,1046),(700,858),(300,668),(705,474),(320,300)]
    b+=rail([(236,1046),(470,990),(700,858),(520,752),(300,668),(500,585),(705,474),(540,372),(320,300)])
    b+=''.join(stop(*p,start=(i==0)) for i,p in enumerate(st))
    pos=[(316,1050,250),(222,782,302),(520,600,354),(270,396,262),(470,176,300)]
    b+=''.join(card(x,y,art.cardw(*T[i],(37,48)),*T[i],fs=(37,48)) for i,(x,y,w) in enumerate(pos))
    b+=pill(600,968,218,'6호선 응암 방면',27)
    return wrap(W,H,b)
def forest(P):
    s=portrait() if P else landscape(); return s[s.index('fill="url(#sky)"/>')+len('fill="url(#sky)"/>'):-len('</svg>')],{}
JOBS={'forest':(forest,['대흥역에서 숲까지,','6호선 한 번이면 됩니다'])}
