"""순서 그림: 무릎 스쿼트, 허리 네 단계, 의자 동작, 러너 동작, 근감소증 살피기"""
from people import *
def tag(cx,y,t,fs,n=None,W=1600):   # 번호가 달린 이름표. cx: 가운데
    pad=fs*.72; r=fs*.68; h=fs*1.95; w=(h/2+r+fs*.36+tw(t,fs)+pad) if n else tw(t,fs)+pad*2; x=min(max(cx-w/2,22),W-22-w)
    o=f'<g filter="url(#sh)"><rect x="{x:.0f}" y="{y:.0f}" width="{w:.0f}" height="{h:.0f}" rx="{h/2:.0f}" fill="{CREAM}"/></g>'; tx=x+pad
    if n: c=x+h/2; tx=c+r+fs*.36; o+=f'<circle cx="{c:.0f}" cy="{y+h/2:.0f}" r="{r:.0f}" fill="{LINE}"/><text x="{c:.0f}" y="{y+h/2+fs*.31:.0f}" font-size="{fs*.88:.0f}" font-weight="700" fill="#fff" text-anchor="middle">{n}</text>'
    return o+f'<text x="{tx:.0f}" y="{y+h/2+fs*.35:.0f}" font-size="{fs}" font-weight="700" fill="{INK}" letter-spacing="-0.5">{t}</text>'
def hill(pts,floor,fill): return f'<path d="{smooth(pts)}L{pts[-1][0]},{floor}L{pts[0][0]},{floor}Z" fill="{fill}"/>'
TINT=[('#EDF2E8','#D5E0D1','#BBCFA2'),('#F6F1E1','#E0E3CA','#C7D3A3'),('#E8F0EA','#CFDDD2','#B2C99A')]
def band(i,y0,f,y1,x0=0,x1=1000,seed=1):   # 세로 그림의 한 줄: 하늘, 산, 땅
    s,r,g=TINT[i%3]; R=random.Random(seed+i*7); w=x1-x0; h=f-y0
    pts=[(x0+w*t,f-h*R.uniform(.20,.46)) for t in (0,.2,.42,.63,.82,1)]
    return f'<rect x="{x0}" y="{y0}" width="{w}" height="{f-y0+2}" fill="{s}"/>'+hill(pts,f+2,r)+f'<rect x="{x0}" y="{f}" width="{w}" height="{y1-f+1}" fill="{g}"/>'
def peak(x,y,s,trail=True):   # 산 하나. (x,y)는 산 아래 가운데
    o=f'<path d="M{x-s*.62:.0f},{y}Q{x-s*.34:.0f},{y-s*.30:.0f} {x-s*.10:.0f},{y-s*.66:.0f}Q{x:.0f},{y-s*.80:.0f} {x+s*.10:.0f},{y-s*.64:.0f}Q{x+s*.30:.0f},{y-s*.30:.0f} {x+s*.62:.0f},{y}Z" fill="#8FAE8C"/><path d="M{x-s*.20:.0f},{y-s*.50:.0f}Q{x-s*.06:.0f},{y-s*.74:.0f} {x:.0f},{y-s*.755:.0f}Q{x+s*.07:.0f},{y-s*.73:.0f} {x+s*.19:.0f},{y-s*.50:.0f}Q{x+s*.08:.0f},{y-s*.56:.0f} {x+s*.02:.0f},{y-s*.50:.0f}Q{x-s*.08:.0f},{y-s*.58:.0f} {x-s*.20:.0f},{y-s*.50:.0f}Z" fill="#DCE5DA"/>'
    if trail: o+=f'<path d="M{x-s*.10:.0f},{y}Q{x+s*.34:.0f},{y-s*.10:.0f} {x+s*.12:.0f},{y-s*.22:.0f}Q{x-s*.24:.0f},{y-s*.34:.0f} {x+s*.04:.0f},{y-s*.46:.0f}Q{x+s*.12:.0f},{y-s*.56:.0f} {x:.0f},{y-s*.74:.0f}" fill="none" stroke="{LINE}" stroke-width="{s*.022:.1f}" stroke-dasharray="{s*.004:.1f} {s*.045:.1f}" stroke-linecap="round"/>'
    return o
def log(x,y,r): return f'<circle cx="{x}" cy="{y:.1f}" r="{r:.1f}" fill="#9A7044"/><circle cx="{x}" cy="{y:.1f}" r="{r*.76:.1f}" fill="#DDBE90"/><circle cx="{x}" cy="{y:.1f}" r="{r*.40:.1f}" fill="none" stroke="#B08A58" stroke-width="{r*.14:.1f}"/>'
def sun(x,y,r): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="#F6E2A6"/>'
def flag(x,y,s): return f'<path d="M{x},{y}v{-s}" stroke="#6B4A2A" stroke-width="{s*.08:.1f}" stroke-linecap="round"/><path d="M{x},{y-s}l{s*.62:.0f},{s*.20:.0f}l{-s*.62:.0f},{s*.22:.0f}Z" fill="{LINE}"/>'
def knee(P):   # 스쿼트 다섯 단계. 통나무 계단을 하나씩 오른다
    W,H,_=lay(P); S=CFG['share']; nm=['의자에서 일어나기','벽 스쿼트','박스 스쿼트','맨몸 스쿼트','무게 들고 스쿼트']; L='b'
    if P:
        k=.585; F=[(0,322,428),(428,700,806),(806,1086,1200)]; b=''.join(band(i,y0,f,y1) for i,(y0,f,y1) in enumerate(F)); fs=41
        b+=sit_stand(270,322,k,L)+wall_squat(790,322,k,L,h=470)+squat(214,700,k,L,box=True)+squat(716,700,k,L)+squat(238,1086,k,L,bellk=True)+peak(745,1088,312)+flag(745,1088-234,40)
        c=[(250,336),(750,336),(250,714),(750,714),(250,1100)]
        return b+''.join(tag(x,y,nm[i],fs,i+1,W) for i,(x,y) in enumerate(c))+tag(745,1100,'주말의 산으로',fs,None,W),{}
    k=.585 if S else .70; f0,dy=(694,42) if S else (722,48); X=[0,326,640,954,1268]; F=[f0-dy*i for i in range(5)]
    b=ridge([(-40,470),(300,430),(620,380),(900,300),(1060,170),(1130,120),(1200,160),(1340,290),(1640,340)],W,H,'#D6E1D3')+ridge([(-40,560),(400,520),(800,470),(1200,400),(1640,380)],W,H,'#C6D6BF')
    b+=f'<path d="M1500,430Q1330,350 1250,300Q1120,250 1180,210Q1210,180 1132,124" fill="none" stroke="{LINE}" stroke-width="8" stroke-dasharray="1 17" stroke-linecap="round"/>'+flag(1131,122,50)
    G=['#A9C08F','#B2C799','#BBCEA4','#C4D5AF','#CDDCBA']
    for i in range(5): b+=f'<path d="M{X[i]-(40 if i==0 else 0)},{F[i]}H{W+40}V{H+40}H{X[i]-(40 if i==0 else 0)}Z" fill="{G[i]}"/>'+(''.join(log(X[i],F[i]+dy*q,dy*.255) for q in (.245,.75)) if i else '')
    cx=[176,488,800,1114,1430]; fs=31 if S else 32
    b+=sit_stand(cx[0]+24,F[0],k,L)+wall_squat(cx[1]+44,F[1],k,L,h=480)+squat(cx[2]-24,F[2],k,L,box=True)+squat(cx[3]-38,F[3],k,L)+squat(cx[4]-6,F[4],k,L,bellk=True)
    return b+''.join(tag(cx[i],F[i]+(22 if S else 26),nm[i],fs,i+1,W) for i in range(5)),{}
def back(P):   # 허리가 아플 때 네 단계
    W,H,_=lay(P); S=CFG['share']; nm=['아프지 않은 방향','숨 쉬며 버티기','엉덩이로 숙이기','무게 더하기']; L='a'
    if P:
        k=.70; fs=43; b=band(0,0,470,598)+band(1,598,1068,1200)
        b+=sun(770,140,48)+conifer(56,470,150)+sway(262,470,k,L)+bird_dog(734,470,.62,L)+hinge(240,1068,k*1.12,L)+deadlift(738,1068,k*1.12,L)
        c=[(250,488),(750,488),(250,1088),(750,1088)]
        return b+''.join(tag(x,y,nm[i],fs,i+1,W) for i,(x,y) in enumerate(c)),{}
    k=.62 if S else .80; g=690
    b=ridge([(-40,430),(240,380),(520,410),(860,300),(1140,360),(1400,270),(1640,330)],W,H,'#D6E1D3')+ridge([(-40,530),(400,490),(820,530),(1240,460),(1640,500)],W,H,'#C6D6BF')+ridge([(-40,626),(400,612),(900,622),(1640,604)],W,H,'#B4CA9C')
    b+=('' if S else sun(1010,130,54))+''.join(conifer(x,y,s,c) for x,y,s,c in ((28,628,120,PINE[1]),(1572,612,130,PINE[0]),(1010,622,90,PINE[1]),(960,624,66,PINE[2])))
    x=[196,640,1118,1424] if S else [204,642,1122,1428]; b+=sway(x[0],g,k,L)+bird_dog(x[1],g,k,L)+hinge(x[2],g,k*1.06,L)+deadlift(x[3],g,k*1.06,L); cx=[206,690,1092,1440]
    return b+''.join(tag(cx[i],g+44,nm[i],36,i+1,W) for i in range(4)),{}
def window(x,y,w,h,seed=3):   # 산이 보이는 창
    r=random.Random(seed); i=f'w{x}{y}'; o=f'<clipPath id="{i}"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8"/></clipPath><g clip-path="url(#{i})"><rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#E4EEE8"/>'
    o+=hill([(x-10,y+h*.52),(x+w*.25,y+h*.34),(x+w*.5,y+h*.46),(x+w*.78,y+h*.26),(x+w+10,y+h*.44)],y+h,'#C6D6BF')+hill([(x-10,y+h*.74),(x+w*.4,y+h*.62),(x+w+10,y+h*.72)],y+h,'#A9C08F')
    o+=''.join(conifer(x+w*q,y+h*1.02,h*r.uniform(.34,.5),r.choice(PINE)) for q in (.08,.2,.62,.76,.92))+'</g>'
    return o+f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="none" stroke="#B98A57" stroke-width="14"/><path d="M{x+w/2:.0f},{y}v{h}" stroke="#B98A57" stroke-width="9"/>'
WALLC,FLOOR,PLANK='#F3EADA','#DDC39A','#CDB083'
def room(x0,y0,f,y1,w):
    return f'<rect x="{x0}" y="{y0}" width="{w}" height="{f-y0+2}" fill="{WALLC}"/><rect x="{x0}" y="{f}" width="{w}" height="{y1-f}" fill="{FLOOR}"/><rect x="{x0}" y="{f-12}" width="{w}" height="12" fill="#E4D4B6"/>'+''.join(f'<path d="M{x0},{f+d}h{w}" stroke="{PLANK}" stroke-width="3"/>' for d in range(44,y1-f,48))
def outside(x0,y0,f,y1,w,seed=5):
    r=random.Random(seed); o=f'<rect x="{x0}" y="{y0}" width="{w}" height="{f-y0+2}" fill="#E8F0EA"/>'; h=f-y0
    o+=hill([(x0,f-h*.42),(x0+w*.3,f-h*.62),(x0+w*.62,f-h*.44),(x0+w,f-h*.58)],f+2,'#CFDDD2')+hill([(x0,f-h*.22),(x0+w*.5,f-h*.30),(x0+w,f-h*.20)],f+2,'#BAD0AE')
    o+=''.join(meta(x0+w*q,f+2,h*s,c) for q,s,c in ((.08,.78,'#7E9F70'),(.92,.86,'#6E8F63'),(.20,.60,'#8FAE7E'),(.80,.62,'#8FAE7E')))
    o=f'<clipPath id="o{x0}"><rect x="{x0}" y="{y0}" width="{w}" height="{y1-y0}"/></clipPath><g clip-path="url(#o{x0})">'+o
    return o+f'<rect x="{x0}" y="{f}" width="{w}" height="{y1-f}" fill="#A9C08F"/><path d="M{x0+w*.06:.0f},{y1}L{x0+w*.26:.0f},{f}H{x0+w*.80:.0f}L{x0+w*.98:.0f},{y1}Z" fill="#E7D5AE"/></g>'
def senior(P):   # 의자 하나로 하는 동작 세 가지와 숲길
    W,H,_=lay(P); S=CFG['share']; nm=['일어났다 앉기 5번','뒤꿈치 들기 5번','한 발로 서기 3번씩','주말에는 숲길로']; L='c'
    if P:
        k=.72; fs=41; b=room(0,0,470,600,500)+room(500,0,470,600,501)+room(0,600,1070,1200,500)+outside(500,600,1070,1200,501)+f'<path d="M0,600H1000M500,0V1200" stroke="{CREAM}" stroke-width="12"/>'
        b+=sit_stand(290,470,k,L)+heel_raise(664,470,k,L)+one_leg(196,1070,k,L)+walker(690,1082,k*.94,'e')+walker(826,1088,k*.90,'c')
        c=[(250,492),(750,492),(250,1092),(750,1092)]
        return b+''.join(tag(x,y,nm[i],fs,i+1 if i<3 else None,W) for i,(x,y) in enumerate(c)),{}
    k=.63 if S else .76; g=706; D=1206
    b=room(0,-10,g,920,D)+outside(D,-10,g,920,W-D+10)+f'<rect x="{D-9}" y="-10" width="18" height="{g+10}" fill="#B98A57"/>'
    if not S: b+=window(236,74,262,186)
    b+=sit_stand(238,g,k,L)+heel_raise(560,g,k,L)+one_leg(966,g,k,L)+walker(1366,g+8,k*(.90 if S else .84),'e')+walker(1482,g+14,k*(.86 if S else .80),'c'); cx=[206,630,1012,1402]
    return b+''.join(tag(cx[i],g+48,nm[i],34,i+1 if i<3 else None,W) for i in range(4)),{}
def run(P):   # 러너가 먼저 익힐 다섯 동작
    W,H,_=lay(P); S=CFG['share']; nm=['스쿼트','힙 힌지','스플릿 스쿼트','뒤꿈치 들기','버티기']; L='d'
    if P:
        k=.56; fs=43; F=[(0,278,384),(384,744,850),(850,1090,1200)]; b=''.join(band(i,y0,f,y1,seed=3) for i,(y0,f,y1) in enumerate(F))
        b+=squat(212,278,k,L)+hinge(740,278,k,L)+split_squat(330,744,k*1.05,L)+heel_one(748,744,k,L)+plank(66,1090,k*1.04,L)
        b+=f'<path d="M500,1092Q640,1064 760,1074T1010,1058V1092Z" fill="#E7D5AE"/>'+meta(560,1072,170,'#8FAE7E')+meta(940,1066,190,'#7E9F70')+runner(738,1078,.355,L)
        c=[(250,292),(750,292),(250,758),(750,758),(250,1104)]
        return b+''.join(tag(x,y,nm[i],fs,i+1,W) for i,(x,y) in enumerate(c))+tag(750,1104,'그리고 흙길로',fs,None,W),{}
    k=.59 if S else .68; g=694
    b=ridge([(-40,400),(260,360),(560,400),(900,270),(1180,330),(1440,230),(1640,290)],W,H,'#D6E1D3')+ridge([(-40,520),(400,500),(800,496),(1200,424),(1640,404)],W,H,'#C6D6BF')
    t=[(-40,574),(400,560),(820,540),(1200,466),(1640,444)]; b+=''.join(meta(x,y,s,c) for x,y,s,c in ((1130,470,200,'#8FAE7E'),(1216,456,240,'#7E9F70'),(1530,436,250,'#7E9F70'),(1592,434,210,'#8FAE7E')))
    b+=f'<path d="{smooth(t)}L1660,476L1200,506L820,584L400,606L-40,620Z" fill="#E7D5AE"/><path d="M-40,620L400,606L820,584L1200,506L1660,476V640H-40Z" fill="#B4CA9C"/>'+ridge([(-40,640),(500,628),(1000,636),(1640,620)],W,H,'#A9C08F')
    b+=('' if S else sun(300,140,54))+runner(1370,476,.40,L); x=[142,456,868,1006,1148] if S else [150,470,880,1022,1140]; cx=[186,480,752,1064,1378]
    b+=squat(x[0],g,k,L)+hinge(x[1],g,k,L)+split_squat(x[2],g,k,L)+heel_one(x[3]+40,g,k,L)+plank(x[4]+30,g,k,L)
    return b+''.join(tag(cx[i],g+44,nm[i],36,i+1,W) for i in range(5)),{}
def sarco(P):   # 집에서 근감소증을 살펴보는 세 가지
    W,H,fs=lay(P); c=[('종아리 둘레','남 34cm, 여 33cm보다 가늘다'),('의자에서 다섯 번','12초 이상 걸린다'),('평소 걸음으로 6m','6초 넘게 걸린다')]; L='c'
    if P:
        b=''; k=.68; fs=(36,43)
        for i in range(3): y0=i*400; b+=room(0,y0,y0+344,y0+400,1000)+(f'<path d="M0,{y0}h1000" stroke="{CREAM}" stroke-width="12"/>' if i else '')
        s,_=calf(210,344,k,L); b+=s+sit_stand(220,744,k,L,cross=True)+walker(170,1144,k*.82,L)+f'<path d="M60,1168H560M60,1152v32M560,1152v32" stroke="{LINE}" stroke-width="7" stroke-linecap="round"/><text x="310" y="1140" font-size="40" font-weight="700" fill="#9A5A1E" text-anchor="middle"></text>'+watch(500,520,66,12)+watch(500,920,66,6)
        for i,y in enumerate((130,530,930)): w=cardw(*c[i],fs); b+=card(1000-30-w,y if i else 120,w,*c[i],fs=fs)
        return b,{}
    k=.72; g=640; fs=(29,35); b=room(0,-10,g,920,1610)+window(1010,84,250,190) if False else room(0,-10,g,920,1610)
    s,_=calf(270,g,k,L); b+=s+sit_stand(800,g,k,L,cross=True)+walker(1260,g,k,L)+watch(980,236,70,12)+watch(1480,250,70,6)
    b+=f'<path d="M1160,{g+34}H1540M1160,{g+18}v32M1540,{g+18}v32" stroke="{LINE}" stroke-width="7" stroke-linecap="round"/>'
    for i,x in enumerate((276,800,1330)): w=cardw(*c[i],fs); b+=card(round(min(max(x-w/2,24),W-24-w)),724,w,*c[i],fs=fs)
    return b,{}
JOBS={'knee':(knee,['무릎이 불편할 때,','스쿼트는 이 순서로']),'back':(back,['허리가 아플 때,','운동 네 단계']),'senior':(senior,['60대 근력 운동,','의자 하나로']),'run':(run,['러너가 먼저 익힐','다섯 가지 동작']),'sarco':(sarco,['근감소증,','집에서 살펴보기'])}
