"""오래된 통증, 단백질, 골반"""
from jobs3 import *
def oak(x,y,s,seed=5,leaf=True,lean=0,cols=('#7E9F70','#8FAE7E','#6F9164','#9DBB86')):
    r=random.Random(seed); o=[]; tips=[]
    def br(x0,y0,a,l,w,d):
        x1,y1=x0+math.cos(a)*l,y0-math.sin(a)*l; o.append(f'<line x1="{x0:.1f}" y1="{y0:.1f}" x2="{x1:.1f}" y2="{y1:.1f}" stroke="#7D6A58" stroke-width="{w:.1f}" stroke-linecap="round"/>')
        if d<3: tips.append((x1,y1))
        if d==0: return
        for da in (r.uniform(.32,.55),-r.uniform(.32,.55)): br(x1,y1,a+da,l*r.uniform(.70,.80),w*.66,d-1)
    br(x,y,math.pi/2+lean,s*.30,s*.055,5)
    return ''.join(o)+''.join(f'<circle cx="{a+r.uniform(-6,6):.1f}" cy="{c+r.uniform(-6,6):.1f}" r="{s*r.uniform(.05,.075):.1f}" fill="{r.choice(cols)}" opacity=".93"/>' for a,c in tips)
def tests(P):   # 검사는 정상인데 아플 때: 뿌리 네 갈래
    W,H,fs=lay(P); c=[('적게, 자주','움직임'),('늘 같은 시간에 일어나기','잠'),('길게 세 번 내쉬기','숨'),('10분이라도 나무 곁으로','바깥')]
    ex='<linearGradient id="soil" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#C9AE86"/><stop offset="1" stop-color="#E4D2B3"/></linearGradient>'
    if P: g=[(-40,548),(260,536),(520,544),(800,532),(1040,544)]; T=(500,548,470); k=[(236,800),(764,800),(236,1010),(764,1010)]; b=ridge([(-40,430),(200,350),(420,390),(700,320),(1040,390)],W,H,'#D3DED0')+ridge([(-40,500),(300,460),(700,490),(1040,456)],W,H,'#C2D2B8')
    else: g=[(-40,470),(400,456),(800,466),(1200,452),(1640,464)]; T=(1090,462,392); k=[(232,680),(620,680),(1030,680),(1386,680)]; b=ridge([(-40,380),(300,330),(620,360),(1000,300),(1300,330),(1640,280)],W,H,'#D3DED0')+ridge([(-40,430),(400,400),(900,420),(1640,390)],W,H,'#C2D2B8')
    b+=f'<path d="{smooth(g)}L{W+40},{H+40}L-40,{H+40}Z" fill="url(#soil)"/><path d="{smooth(g)}" fill="none" stroke="#A9BF93" stroke-width="22"/>'
    x,y,s=T; ends=[(px,py) for px,py in k]
    def root(px,py,w,off=0,f=.42):
        my=y+(py-y)*f
        d=f'M{x+off},{y-6}C{x+off},{my:.0f} {px},{my-20:.0f} {px},{py}'; return ''.join(f'<path d="{d}" fill="none" stroke="#7D6A58" stroke-width="{q}" stroke-linecap="round"/>' for q in (w,))
    if P: b+=root(118,985,13,-16,.16)+root(882,985,13,16,.16)+root(300,775,16,-7)+root(700,775,16,7)
    else: b+=''.join(root(px,py-10,16,[-12,-5,3,12][i]) for i,(px,py) in enumerate(ends))
    for (px,py),sg in zip(ends if not P else [(300,740),(700,740)],(1,-1,1,-1)): b+=f'<path d="M{px},{py-60}q{sg*26},16 {sg*34},52" fill="none" stroke="#7D6A58" stroke-width="7" stroke-linecap="round"/>'
    b+=f'<path d="M{x-46},{y+14}Q{x-14},{y-14} {x-11},{y-70}L{x+11},{y-70}Q{x+14},{y-14} {x+46},{y+14}Z" fill="#7D6A58"/>'+oak(x,y-10,s)
    for i,(px,py) in enumerate(ends): w=cardw(*c[i],fs); b+=card(round(min(max(px-w/2,40),W-40-w)),py,w,*c[i],fs=fs)
    return b,{'extra':ex}
def protein(P):   # 밥상 위 단백질
    W,H,_=lay(P); S=CFG['share']; fs=(35,47) if P else (29,42); r=random.Random(4)
    c=[('달걀 한 개','7~8g'),('두부 4분의 1모쯤','8g'),('생선 작은 한 토막','8g'),('살코기 탁구공만큼','8g'),('우유 한 컵','6g'),('밥 한 공기','6g')]
    b=f'<rect y="-10" width="{W}" height="{H+20}" fill="#E9D7B8"/>'+''.join(f'<rect y="{y}" width="{W}" height="3" fill="#D8C19B"/>' for y in range(90,H,150))+''.join(f'<path d="M{r.uniform(0,W):.0f},{r.uniform(0,H):.0f}q60,-8 130,0" stroke="#DCC6A1" stroke-width="3" fill="none"/>' for _ in range(16))
    def plate(x,y,q,c1='#FFFDF6',c2='#EFE7D6'): return f'<ellipse cx="{x}" cy="{y+q*.09:.0f}" rx="{q*1.02:.0f}" ry="{q:.0f}" fill="#B99C6E" opacity=".35"/><circle cx="{x}" cy="{y}" r="{q}" fill="{c1}"/><circle cx="{x}" cy="{y}" r="{q*.74:.0f}" fill="{c2}"/>'
    def egg(x,y,q): return plate(x,y,q,'#C9D8C0','#DCE6D4')+f'<path d="M{x-q*.46:.0f},{y-q*.05:.0f}C{x-q*.5:.0f},{y-q*.5:.0f} {x-q*.02:.0f},{y-q*.56:.0f} {x+q*.2:.0f},{y-q*.42:.0f}C{x+q*.6:.0f},{y-q*.34:.0f} {x+q*.52:.0f},{y+q*.12:.0f} {x+q*.38:.0f},{y+q*.3:.0f}C{x+q*.2:.0f},{y+q*.56:.0f} {x-q*.42:.0f},{y+q*.46:.0f} {x-q*.46:.0f},{y-q*.05:.0f}Z" fill="#FFFFFF"/><circle cx="{x}" cy="{y-q*.03:.0f}" r="{q*.22:.0f}" fill="#F0A93E"/><circle cx="{x-q*.07:.0f}" cy="{y-q*.1:.0f}" r="{q*.06:.0f}" fill="#F9D28A"/>'
    def tofu(x,y,q): return plate(x,y,q,'#B7C7C6','#CEDAD8')+''.join(f'<g transform="translate({x+dx*q:.0f} {y+dy*q:.0f}) rotate({a})"><rect x="{-q*.2:.0f}" y="{-q*.12:.0f}" width="{q*.4:.0f}" height="{q*.36:.0f}" rx="5" fill="#E9DFC4"/><rect x="{-q*.2:.0f}" y="{-q*.2:.0f}" width="{q*.4:.0f}" height="{q*.34:.0f}" rx="5" fill="#FFFBEB"/></g>' for dx,dy,a in ((-.26,-.22,-8),(.24,-.24,10),(-.24,.24,6),(.26,.22,-10)))+''.join(f'<circle cx="{x+dx*q:.0f}" cy="{y+dy*q:.0f}" r="{q*.045:.0f}" fill="none" stroke="#6F9164" stroke-width="5"/>' for dx,dy in ((-.02,-.02),(-.3,-.24),(.3,.2),(.1,-.36)))
    def fish(x,y,q): return plate(x,y,q)+f'<g transform="translate({x} {y}) rotate(-14)"><path d="M{q*.36:.0f},0L{q*.64:.0f},{-q*.2:.0f}Q{q*.55:.0f},0 {q*.64:.0f},{q*.2:.0f}Z" fill="#8FA3A8"/><path d="M{-q*.58:.0f},0C{-q*.36:.0f},{-q*.34:.0f} {q*.16:.0f},{-q*.3:.0f} {q*.44:.0f},0C{q*.16:.0f},{q*.3:.0f} {-q*.36:.0f},{q*.34:.0f} {-q*.58:.0f},0Z" fill="#A9BAC0"/><path d="M{-q*.56:.0f},{q*.02:.0f}C{-q*.3:.0f},{q*.12:.0f} {q*.16:.0f},{q*.1:.0f} {q*.42:.0f},{q*.01:.0f}C{q*.16:.0f},{q*.3:.0f} {-q*.36:.0f},{q*.34:.0f} {-q*.56:.0f},{q*.02:.0f}Z" fill="#DDE5E6"/><circle cx="{-q*.40:.0f}" cy="{-q*.05:.0f}" r="{q*.035:.1f}" fill="#3B3F40"/><path d="M{-q*.28:.0f},{-q*.18:.0f}q{q*.07:.0f},{q*.17:.0f} 0,{q*.34:.0f}" fill="none" stroke="#7E9297" stroke-width="5" stroke-linecap="round"/>'+''.join(f'<path d="M{q*t:.0f},{-q*.17:.0f}l{q*.09:.0f},{q*.2:.0f}" stroke="#7E9297" stroke-width="6" stroke-linecap="round"/>' for t in (-.10,.05,.18))+'</g>'
    def meat(x,y,q): return plate(x,y,q,'#D9C9AE','#E9DDC6')+f'<circle cx="{x}" cy="{y+q*.05:.0f}" r="{q*.36:.0f}" fill="#8E5237"/><circle cx="{x}" cy="{y}" r="{q*.36:.0f}" fill="#B26E4C"/><path d="M{x-q*.22:.0f},{y-q*.12:.0f}Q{x-q*.1:.0f},{y-q*.26:.0f} {x+q*.08:.0f},{y-q*.24:.0f}" fill="none" stroke="#D49C78" stroke-width="7" stroke-linecap="round"/>'+''.join(f'<path d="M{x+dx*q:.0f},{y+dy*q:.0f}l{q*.16:.0f},{q*.16:.0f}" stroke="#8E5237" stroke-width="6" stroke-linecap="round"/>' for dx,dy in ((-.12,-.02),(.02,-.1),(-.02,.12)))+f'<path d="M{x+q*.36:.0f},{y+q*.40:.0f}q{q*.16:.0f},{-q*.18:.0f} {q*.24:.0f},{-q*.02:.0f}q{-q*.08:.0f},{q*.14:.0f} {-q*.24:.0f},{q*.02:.0f}Z" fill="#7E9F70"/>'
    def milk(x,y,q): return f'<ellipse cx="{x}" cy="{y+q*.08:.0f}" rx="{q*.72:.0f}" ry="{q*.70:.0f}" fill="#B99C6E" opacity=".35"/><circle cx="{x}" cy="{y}" r="{q*.70:.0f}" fill="#DCE7E8"/><circle cx="{x}" cy="{y}" r="{q*.60:.0f}" fill="#FFFFFF"/><path d="M{x-q*.36:.0f},{y-q*.22:.0f}Q{x-q*.2:.0f},{y-q*.42:.0f} {x+q*.06:.0f},{y-q*.42:.0f}" fill="none" stroke="#EEF2F0" stroke-width="10" stroke-linecap="round"/>'
    def rice(x,y,q): return plate(x,y,q*.86,'#8FA9A6','#7C9794')+f'<circle cx="{x}" cy="{y}" r="{q*.62:.0f}" fill="#FFFFFF"/>'+''.join(f'<ellipse cx="{x+math.cos(t)*q*d:.0f}" cy="{y+math.sin(t)*q*d:.0f}" rx="{q*.055:.1f}" ry="{q*.028:.1f}" transform="rotate({a:.0f} {x+math.cos(t)*q*d:.0f} {y+math.sin(t)*q*d:.0f})" fill="#E8E4D8"/>' for t,d,a in [(r.uniform(0,6.28),.54*math.sqrt(r.random()),r.uniform(0,180)) for _ in range(46)])
    F=[egg,tofu,fish,meat,milk,rice]
    if S: pos=[(145+262*i,520,100,652) for i in range(6)]
    elif P: pos=[(262+476*(i%2),146+392*(i//2),112,250+392*(i//2)) for i in range(6)]
    else: pos=[(280+520*(i%3),178+436*(i//3),130,296+436*(i//3)) for i in range(6)]
    for i,(x,y,q,cy) in enumerate(pos): f=(25,40) if S else fs; w=cardw(*c[i],f); b+=F[i](x,y,q)+card(round(x-w/2),cy,w,*c[i],fs=f)
    return b,{}
def pelvic(P):   # 골반: 숲의 나무도 좌우가 조금씩 다르다
    W,H,fs=lay(P); c=[('두 다리 길이를 정밀하게 재 보면','열에 아홉은 조금 다릅니다'),('그 차이는 평균','5mm 정도입니다')]
    def lop(x,y,s,d,cols=('#7E9F70','#8FAE7E','#9DBB86')):
        t=f'<path d="M{x-s*.035:.0f},{y}Q{x-s*.02:.0f},{y-s*.3:.0f} {x+d*s*.10-s*.02:.0f},{y-s*.52:.0f}L{x+d*s*.10+s*.02:.0f},{y-s*.52:.0f}Q{x+s*.03:.0f},{y-s*.3:.0f} {x+s*.035:.0f},{y}Z" fill="#8B7355"/>'
        e=[(-.17,-.56,.17,.17),(.17,-.56,.17,.17),(0,-.76,.20,.21)] if d==0 else [(-d*.13,-.55,.13,.12),(d*.24,-.58,.21,.19),(d*.08,-.78,.19,.19)]
        return t+''.join(f'<ellipse cx="{x+a*s:.0f}" cy="{y+b*s:.0f}" rx="{p*s:.0f}" ry="{q*s:.0f}" fill="{cols[i%3]}"/>' for i,(a,b,p,q) in enumerate(e))
    D=[1,-1,.7,-1,1,-.6,1,0,-1,.8]; pale=('#D9C27A','#E4D08F','#EBDCA8')
    if P:
        b='<circle cx="815" cy="120" r="58" fill="#F2DDA0" opacity=".9"/>'+ridge([(-40,330),(200,240),(420,290),(700,200),(1040,300)],W,H,'#C9D5C6')+ridge([(-40,560),(300,520),(700,550),(1040,510)],W,H,'#B9CBAE')+ridge([(-40,850),(300,826),(700,850),(1040,816)],W,H,'#A9C08F')
        for i,d in enumerate(D): x=110+195*(i%5); y=[610,900][i//5]+(i%2)*14; b+=lop(x,y,[230,212,240,220,236,226,238,224,214,232][i],d,*( [pale] if d==0 else []))
        w=[cardw(*x,fs) for x in c]; return b+card(60,60,w[0],*c[0],fs=fs)+card(60,1000,w[1],*c[1],fs=fs),{}
    b='<circle cx="1180" cy="150" r="62" fill="#F2DDA0" opacity=".9"/>'+ridge([(-40,470),(300,400),(620,430),(960,320),(1300,360),(1640,280)],W,H,'#C9D5C6')+ridge([(-40,600),(400,560),(900,590),(1640,540)],W,H,'#B9CBAE')+ridge([(-40,690),(400,664),(900,690),(1640,660)],W,H,'#A9C08F')
    for i,d in enumerate(D): x=112+153*i; b+=lop(x,680+(i%3)*8,[262,236,274,248,268,240,276,252,236,262][i],d,*([pale] if d==0 else []))
    w=[cardw(*x,fs) for x in c]; t=w[0]+w[1]+40; x=(1600-t)//2
    return b+card(x,728,w[0],*c[0],fs=fs)+card(x+w[0]+40,728,w[1],*c[1],fs=fs),{}
JOBS={'tests':(tests,['검사는 정상인데','왜 계속 아플까요?']),'protein':(protein,['단백질, 가루보다','밥상부터 보세요']),'pelvic':(pelvic,['골반이 틀어졌다는 말','걱정하기 전에'])}
