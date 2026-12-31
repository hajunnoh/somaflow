"""쉬는 날의 갈림길, 퇴근하고 걸어오는 길"""
import random
from jobs3 import *
from jobs3 import snowpine
from people import man, walker
ROAD='#E6D7B8'; EDGE='#CDBB96'
def roads(rs,c=ROAD,e=EDGE):   # 흙길. rs: (점들, 너비). 가장자리를 먼저 모두 그려야 갈림길의 이음매가 보이지 않는다
    line=lambda pts,w,k: f'<path d="{smooth(pts)}" fill="none" stroke="{k}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
    return ''.join(line(p,w+7,e) for p,w in rs)+''.join(line(p,w,c) for p,w in rs)
def bare(x,y,s,c='#8B7A68'):   # 잎이 진 겨울나무
    r=random.Random(int(x+y)); o=[]
    def br(x0,y0,a,l,w,d):
        x1,y1=x0+math.cos(a)*l,y0-math.sin(a)*l; o.append(f'<line x1="{x0:.1f}" y1="{y0:.1f}" x2="{x1:.1f}" y2="{y1:.1f}" stroke="{c}" stroke-width="{w:.1f}" stroke-linecap="round"/>')
        if d:
            for da in (r.uniform(.30,.52),-r.uniform(.30,.52)): br(x1,y1,a+da,l*r.uniform(.68,.78),w*.66,d-1)
    br(x,y,math.pi/2,s*.32,s*.05,4); return ''.join(o)
def smoke(x,y,s): return ''.join(f'<circle cx="{x+dx*s:.0f}" cy="{y-dy*s:.0f}" r="{q*s:.0f}" fill="#FFFFFF" opacity="{a}"/>' for dx,dy,q,a in ((0,.10,.07,.85),(.09,.27,.10,.7),(.05,.48,.13,.5),(.18,.72,.16,.32))[:3 if CFG['share'] else 4])
def cabin(x,y,s):   # 불 켜진 집: 굴뚝에서 연기가 오른다
    return f'<rect x="{x+s*.20:.0f}" y="{y-s*1.02:.0f}" width="{s*.13:.0f}" height="{s*.34:.0f}" fill="#9C7350"/>'+smoke(x+s*.265,y-s*1.02,s)+house(x,y,s)+f'<path d="M{x-s*.56:.0f},{y-s*.52:.0f}L{x:.0f},{y-s:.0f}L{x+s*.56:.0f},{y-s*.52:.0f}L{x+s*.44:.0f},{y-s*.52:.0f}L{x:.0f},{y-s*.86:.0f}L{x-s*.44:.0f},{y-s*.52:.0f}Z" fill="#FFFFFF"/>'
def bench(x,y,s):
    return (f'<g fill="#A9794A"><rect x="{x-s*.5:.0f}" y="{y-s*.62:.0f}" width="{s}" height="{s*.11:.0f}" rx="4"/><rect x="{x-s*.5:.0f}" y="{y-s*.46:.0f}" width="{s}" height="{s*.11:.0f}" rx="4"/><rect x="{x-s*.56:.0f}" y="{y-s*.27:.0f}" width="{s*1.12:.0f}" height="{s*.11:.0f}" rx="4"/></g>'
            f'<g fill="#7A6450"><rect x="{x-s*.42:.0f}" y="{y-s*.64:.0f}" width="{s*.07:.0f}" height="{s*.64:.0f}"/><rect x="{x+s*.35:.0f}" y="{y-s*.64:.0f}" width="{s*.07:.0f}" height="{s*.64:.0f}"/></g>')
def cardc(cx,y,a,b,fs): w=cardw(a,b,fs); return card(round(cx-w/2),y,w,a,b,fs=fs)
def restday(P):   # 오늘은 쉴까, 움직일까: 집으로, 볕 드는 의자로, 숲길로 갈라지는 겨울 길
    W,H,fs=lay(P); r=random.Random(8); C=[('열 · 몸살 · 배탈','오늘은 쉬기'),('숙취 · 잠 부족','볕에서 짧은 산책'),('콧물 · 코막힘','평소의 절반만')]
    pines=lambda *a: scatter(lambda x,y,s,_:snowpine(x,y,s),*a,[0],r)
    if P:
        b='<circle cx="500" cy="150" r="96" fill="#F8E7B8" opacity=".55"/><circle cx="500" cy="150" r="62" fill="#F3CD72"/>'
        b+=ridge([(-40,430),(180,360),(400,400),(640,330),(860,376),(1040,330)],W,H,'#D3DEE0')+ridge([(-40,560),(260,520),(560,548),(820,500),(1040,530)],W,H,'#E3EAEA')
        b+=pines(690,985,lambda x:575,7,120,176)+ridge([(-40,690),(300,650),(640,668),(1040,630)],W,H,'#F3F5F3')
        b+=roads([([(500,1260),(504,1120),(500,980)],52),([(500,980),(430,900),(300,840),(226,730)],38),([(500,980),(520,860),(500,712)],32),([(500,980),(600,900),(740,830),(806,690)],38)])
        b+=cabin(196,716,196)+bare(612,690,190)+bench(500,700,120)+pines(850,985,lambda x:800,2,150,176)
        b+=walker(504,1150,.27,'b')
        b+=cardc(196,914,*C[0],fs)+cardc(500,300,*C[1],fs)+cardc(800,914,*C[2],fs)
        return b,{'bg':'url(#wsky)','extra':sky('#DCE8EE','#EEF1EC','#F7F3E8','wsky')}
    b='<circle cx="960" cy="150" r="98" fill="#F8E7B8" opacity=".55"/><circle cx="960" cy="150" r="62" fill="#F3CD72"/>'
    b+=ridge([(-40,470),(260,420),(560,450),(860,392),(1180,420),(1400,360),(1640,392)],W,H,'#D3DEE0')+ridge([(-40,560),(340,528),(760,552),(1180,506),(1640,520)],W,H,'#E3EAEA')
    b+=pines(1210,1590,lambda x:560,9,120,180)+ridge([(-40,660),(420,628),(900,650),(1300,612),(1640,628)],W,H,'#F3F5F3')
    b+=roads([([(800,980),(796,900),(806,800)],50),([(806,800),(700,756),(500,742),(338,690)],36),([(806,800),(868,742),(918,676)],30),([(806,800),(960,764),(1180,734),(1336,640)],36)])
    b+=cabin(300,676,210)+bare(1040,664,206)+bench(922,668,120)+pines(1420,1590,lambda x:742,3,150,186)
    b+=walker(798,872,.235,'b')
    b+=cardc(430,760,*C[0],fs)+cardc(946,300,*C[1],fs)+cardc(1190,770,*C[2],fs)
    if CFG['share']: b=f'<g transform="translate(0 -46)">{b}</g>'   # 공유 그림은 아래가 잘리므로 조금 올린다
    return b,{'bg':'url(#wsky)','extra':sky('#DCE8EE','#EEF1EC','#F7F3E8','wsky')}
def tower(x,y,w,h,c,lit,seed):   # 저녁 사무실 건물. 몇 층은 아직 불이 켜져 있다
    r=random.Random(seed); o=f'<rect x="{x}" y="{y-h}" width="{w}" height="{h}" rx="6" fill="{c}"/>'; n=max(2,int(w//34)); g=w/(n+.5)
    for j in range(int((h-24)//34)):
        for i in range(n): o+=f'<rect x="{x+g*(i+.42):.1f}" y="{y-h+20+j*34:.1f}" width="{g*.56:.1f}" height="16" rx="3" fill="{"#F9D98C" if r.random()<lit else "#FFFFFF"}" opacity="{.95 if lit else .5}"/>'
    return o
def afterwork(P):   # 공덕역 빌딩에서 경의선숲길을 지나 소마플로우까지
    W,H,fs=lay(False); r=random.Random(4)
    b='<circle cx="1086" cy="398" r="104" fill="#FBD9A0" opacity=".55"/><circle cx="1086" cy="398" r="64" fill="#F4B25E"/>'
    b+=ridge([(-40,520),(300,486),(640,508),(960,440),(1240,470),(1640,420)],W,H,'#DCC9B4')+ridge([(-40,620),(420,590),(860,612),(1260,560),(1640,580)],W,H,'#B9C3A0')
    for a in ((40,690,150,250,'#B9A99A',.42,1),(170,690,120,316,'#A89A8F',.36,2),(300,690,150,212,'#C4B3A0',.45,3)): b+=tower(*a)
    b+=ridge([(-40,696),(400,676),(900,700),(1640,664)],W,H,'#A9BF93')
    b+=scatter(meta,520,1130,lambda x:706,13,170,236,['#7E9F70','#6F9164','#8FAE7E'],r)
    b+=roads([([(-40,806),(260,778),(560,768),(860,776),(1120,760),(1330,722)],48)])
    b+=f'<rect x="1290" y="430" width="230" height="290" rx="8" fill="#EADFCB"/>'+''.join(f'<rect x="{1312+i*66}" y="{456+j*62}" width="52" height="40" rx="4" fill="{"#F9D98C" if j==0 else "#FFFFFF"}" opacity="{1 if j==0 else .75}"/>' for j in range(4) for i in range(3))
    b+=scatter(round_,1180,1270,lambda x:734,2,130,150,SAGE,r)+scatter(round_,1530,1600,lambda x:740,2,140,160,SAGE,r)
    b+=walker(640,806,.30,'a')
    b+=cardc(230,604,'퇴근하고','공덕역 1번 출구',fs)+cardc(822,384,'걸어서 10분','경의선숲길',fs)+cardc(1388,300,'평일 밤 10시까지','소마플로우',fs)
    return b,{'bg':'url(#esky)','extra':sky('#F3DDC0','#FAEBD2','#FBF3E2','esky')}
JOBS={'restday':(restday,['감기 걸렸을 때 운동,','쉴까요 움직일까요?'])}
WEEKS=[11,12,8,13,14,15,10,16.5,18,19.5,12,21.1]   # 하프마라톤 12주, 한 주에 한 번 있는 긴 달리기(km)
def tentlet(x,y,s): return f'<path d="M{x-s*.62:.0f},{y:.0f}L{x:.0f},{y-s*.74:.0f}L{x+s*.62:.0f},{y:.0f}Z" fill="#E0B25C"/><path d="M{x-s*.18:.0f},{y:.0f}L{x:.0f},{y-s*.72:.0f}L{x+s*.18:.0f},{y:.0f}Z" fill="#8A6A3A"/>'
def flag(x,y,s): return f'<line x1="{x}" y1="{y}" x2="{x}" y2="{y-s}" stroke="#6B5A48" stroke-width="6" stroke-linecap="round"/><path d="M{x+2},{y-s}L{x+s*.72:.0f},{y-s*.76:.0f}L{x+2},{y-s*.52:.0f}Z" fill="{LINE}"/>'
def half(P):   # 하프마라톤 12주: 봉우리는 긴 달리기, 골짜기는 쉬어 가는 주
    W,H,fs=lay(P); r=random.Random(12); share=CFG['share']
    x0,dx,base,k=(66,79,1010,29) if P else (640,80,790,20) if share else (120,124,770,24)
    X=[x0+dx*i for i in range(12)]; Y=[base-k*w for w in WEEKS]; pts=([(-60,base-k*6),(180,base-k*6.8),(400,base-k*8.2),(560,base-k*9.8)] if share else [(-60,base-k*9),(X[0]-dx*.5,base-k*9.6)])+list(zip(X,Y))+[(X[-1]+dx*.62,base-k*15),(W+60,base-k*14)]
    sx,sy=(700,318) if P else (1010,170); b=f'<circle cx="{sx}" cy="{sy}" r="96" fill="#FBE3B0" opacity=".6"/><circle cx="{sx}" cy="{sy}" r="60" fill="#F4C25E"/>' if not share else ''
    b+=ridge([(-40,base-k*12),(W*.2,base-k*15.5),(W*.45,base-k*13),(W*.7,base-k*19),(W+40,base-k*16)],W,H,'#DDE5D6')+ridge([(-40,base-k*8.5),(W*.3,base-k*12),(W*.62,base-k*10),(W+40,base-k*13.5)],W,H,'#CBD8C2')
    b+=ridge(pts,W,H,'#93AD8C')
    b+=ridge([(-40,base-k*2.2),(W*.35,base-k*3.4),(W*.7,base-k*2.4),(W+40,base-k*3.6)],W,H,'#7F9C78')+scatter(meta if not P else round_,20,W-20,lambda x:base+k*.6,9 if not share else 11,96,140,['#6F9164','#7E9F70','#8FAE7E'],r)+ridge([(-40,base+k*.2),(W*.5,base-k*.5),(W+40,base+k*.3)],W,H,'#BDCDA2')
    n=26 if P else 24 if share else 32
    for i,(x,y) in enumerate(zip(X,Y)):
        t='21.1' if i==11 else f'{WEEKS[i]:g}'; rest=i in(2,6,10)
        if i==11: b+=flag(x,round(y),n*2.6)
        elif rest and i!=10: b+=tentlet(x,y+3,n*1.1)
        if i==11: b+=f'<text x="{x-n*.55:.0f}" y="{y-n*1.5:.0f}" font-size="{n*1.12:.0f}" font-weight="800" fill="{INK}" text-anchor="end">{t}</text>'
        else: b+=f'<text x="{x:.0f}" y="{y-(n*1.25 if rest and i!=10 else n*.62):.0f}" font-size="{n}" font-weight="800" fill="{INK if not rest else "#8A5A2A"}" text-anchor="middle">{t}</text>'
        b+=f'<text x="{x:.0f}" y="{base+k*1.9:.0f}" font-size="{n*.74:.0f}" font-weight="600" fill="#5F6B4C" text-anchor="middle">{i+1}주</text>'
    if share: return b,{'bg':'url(#hsky)','extra':sky('#F4E7CF','#F8F0DF','#FBF6EA','hsky')}
    C=[('이틀은 편하게 5~6km','긴 달리기는 한 주에 한 번'),('3주와 7주','쉬어 가는 골짜기'),('11주부터','마지막 두 주는 가볍게')]
    if P: b+=cardc(500,64,*C[0],fs)+cardc(246,392,*C[1],fs)+cardc(724,742,*C[2],fs)
    else: b+=cardc(360,120,*C[0],fs)+cardc(616,540,*C[1],fs)+cardc(1354,552,*C[2],fs)
    return b,{'bg':'url(#hsky)','extra':sky('#F4E7CF','#F8F0DF','#FBF6EA','hsky')}
JOBS['half']=(half,['하프마라톤 준비기간,','10km를 달린다면 12주'])
