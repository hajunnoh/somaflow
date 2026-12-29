"""말린 어깨와 굽은 등(팔 들어 보기, 집에서 하는 네 가지), 40·50대 근력 운동"""
from jobs8 import *
def seat_arm(x,g,k,look='b',slump=False):   # 의자에 앉아 팔을 끝까지 들기. slump: 등을 둥글게 만 자세
    hp=(-TH*math.sin(rad(88)),27-27-SK-math.cos(rad(88))*TH)
    kw=dict(shp=(hp[0]+62,hp[1]-146),spine=(hp[0]-46,hp[1]-92),head=52,arm=(126,131)) if slump else dict(arm=(163,167),head=-2)
    s,J=man(x,g,k,near=(88,0),torso=22 if slump else 0,arm2=(8,64),look=look,**kw); return chair(x-34*k,g,k,h=150)+s,J
def armlift(P):   # 등을 말고 앉았을 때와 펴고 앉았을 때, 팔이 올라가는 높이
    W,H,_=lay(P); S=CFG['share']; N=[('등을 말고 앉으면','팔이 여기까지'),('등을 펴고 앉으면','팔이 더 높이')]; L='b'
    if P:
        fs=(40,48); k=.80; b=''; low=0
        for i,sl in enumerate((True,False)):
            y0=i*600; g=y0+524; b+=room(0,y0,g,y0+600,1000)+(f'<path d="M0,{y0}h1000" stroke="{CREAM}" stroke-width="12"/>' if i else ''); s,J=seat_arm(350,g,k,L,sl); hx,hy=J['ha']
            if not i: low=hy-y0
            y=y0+low; b+=dots((hx+(34 if not i else 60)*k,y),(560 if i else 900,y),k)+s+(arc([(570,y-12*k),(578,(y+hy)/2),(570,hy-6*k)],k) if i else ''); w=cardw(*N[i],fs); b+=card(1000-40-w,round(y+40),w,*N[i],fs=fs)
        return b,{}
    k=.78 if S else 1.0; g=688 if S else 716; xs=(690,1290) if S else (450,1080); b=room(0,-10,g,920,1610)+('' if S else window(1296,112,236,250))
    a,J1=seat_arm(xs[0],g,k,L,True); c,J2=seat_arm(xs[1],g,k,L); y1,y2=J1['ha'][1],J2['ha'][1]; e=J2['ha'][0]+80*k
    b+=dots((J1['ha'][0]+34*k,y1),(e,y1),k)+a+c+arc([(e,y1-10*k),(e+8*k,(y1+y2)/2),(e,y2-6*k)],k); fs=(30,40)
    for i,x in enumerate(xs): w=cardw(*N[i],fs); b+=card(round(x-40*k-w/2),g+(36 if S else 42),w,*N[i],fs=fs)
    return b,{}
def chair_open(x,g,k,look='b'):   # 의자 등받이에 등을 기대고 뒷머리를 받친 채 가슴을 천장 쪽으로 연다
    hp=(-TH*math.sin(rad(88)),27-27-SK-math.cos(rad(88))*TH); sh=(hp[0]-52,hp[1]-160); hd=up(sh,-34,68); h=(x+(hd[0]-20)*k,g+(hd[1]+16-27)*k)
    kw=dict(near=(88,0),shp=sh,spine=(hp[0]+22,hp[1]-92),torso=-18,head=-34,look=look); s,J=man(x,g,k,grab=h,grab2=(h[0]+4*k,h[1]-2*k),elbow=1,**kw)
    p=J['sh']; return chair(x-34*k,g,k,h=150)+s+arc([(p[0]+96*k,p[1]+40*k),(p[0]+116*k,p[1]-28*k),(p[0]+76*k,p[1]-84*k)],k)
def wall_slide(x,g,k,look='b'):   # 벽에 손날을 대고 미끄러지듯 팔을 올린다
    wx=x+150*k; q=(wx-13*k,g-640*k); _,J=man(x,g,k,torso=4,grab=q,look=look); lo=(wx-13*k,g-500*k)
    a,_=man(x,g,k,torso=4,grab=lo,grab2=(lo[0],lo[1]-6*k),elbow=1,head=-4,look=look); s,J=man(x,g,k,torso=4,grab=q,grab2=(q[0],q[1]-7*k),elbow=1,head=-10,look=look)
    return wall(wx,g,700*k,26*k)+s+arc([(wx+56*k,g-470*k),(wx+66*k,g-540*k),(wx+56*k,g-612*k)],k)
def row4(F,N,g=652,fs=(29,36)):   # 폭이 다른 동작을 한 줄로. F: (그리는 함수, 자리, 크기, 이름표 가운데)
    S=CFG['share']; b=room(0,-10,g,920,1610)
    for (fn,x,k,cx),n in zip(F,N): k*=.92 if S else 1; w=cardw(*n,fs); b+=fn(x,g,k)+card(round(min(max(cx-w/2,24),1576-w)),g+76,w,*n,fs=fs)
    return b,{}
def roundmoves(P):
    L='b'; N=[('의자에 기대어','가슴 열기 5번'),('벽에 손을 대고','팔 올리기 8번'),('팔꿈치를 뒤로','밴드 당기기 10번'),('네발로 엎드려','팔다리 뻗기 5번씩')]
    if P: return trio(P,[(L_(chair_open,L),-60,.80,.60),(L_(wall_slide,L),62,.72,.53),(L_(band_row,L),160,.76,.56),(L_(bird_dog,L),24,.70,.60)],N)
    return row4([(L_(chair_open,L),276,.74,196),(L_(wall_slide,L),486,.70,530),(L_(band_row,L),744,.74,850),(L_(bird_dog,L),1318,.64,1330)],N)
def one_arm_row(x,g,k,look='a'):   # 의자를 짚고 숙여, 무게를 옆구리로 당긴다
    kw=dict(near=(34,-10),far=ik((-56.7,-266.7),(36,0),TH,SK,1),torso=58,head=50,look=look); _,J=man(x,g,k,arm=(0,0),**kw); sx,sy=J['sh']; q=(sx+74*k,g-(CH+16)*k); h=(sx-66*k,sy+76*k)
    s,J=man(x,g,k,grab=h,grab2=q,elbow=-1,hold=bell(h[0]+2*k,h[1]-2*k,k*.92),**kw); return chair(q[0]-34*k,g,k,flip=True)+s+arc([(J['hip'][0]-54*k,h[1]+70*k),(J['hip'][0]-70*k,h[1]+10*k),(J['hip'][0]-52*k,h[1]-50*k)],k)
def bench_push(x,g,k,look='a',h=250):   # x: 발목. 탁자를 짚고 몸을 곧게 편 채 밀기
    p=52; ah=toe_drop(p); hy=h+12+88; L_b=TH+SK+TO; a=math.degrees(math.asin((hy-ah)/L_b)); hp=((TH+SK)*math.cos(rad(a)),27-ah-(TH+SK)*math.sin(rad(a))); sh=(hp[0]+TO*math.cos(rad(a)),hp[1]-TO*math.sin(rad(a)))
    t=(x+(sh[0]+18)*k,g-(h+12)*k); s,J=man(x,g,k,hip=hp,near=(a-90,a-90),torso=90-a,grab=t,grab2=(t[0]+14*k,t[1]),elbow=-1,head=70-a*.6,look=look,pitch=p,pitch2=p); return table(t[0]-66*k,g,k,w=230,h=h-18)+s
def hike(x,g,k,look='a'): return man(x,g,k,near=(38,-14),far=(-18,-45),torso=14,arm=(-26,-4),arm2=(40,64),look=look,pitch2=40,pack='#C0603A')[0]
def midlife(P):   # 앉기, 당기기, 밀기에 주말의 산을 더한다
    W,H,_=lay(P); L='a'; N=[('무게를 안고','앉았다 일어서기'),('의자를 짚고','옆구리로 당기기'),('탁자를 짚고','몸을 곧게 밀기'),('주말에는','배낭 메고 산으로')]
    fn=[lambda x,g,k:squat(x,g,k,L,box=True,bellk=True),L_(one_arm_row,L),L_(bench_push,L),L_(hike,L)]
    if P:
        b=room(0,0,440,600,500)+room(500,0,440,600,501)+room(0,600,1040,1200,500)+outside(500,600,1040,1200,501)+f'<path d="M0,600H1000M500,0V1200" stroke="{CREAM}" stroke-width="12"/>'; fs=(36,43)
        for i,(x,k) in enumerate(((236,.64),(684,.62),(76,.56),(752,.62))): gy=440+600*(i//2); b+=fn[i](x,gy,k); w=cardw(*N[i],fs); b+=card(round(250+500*(i%2)-w/2),gy+10,w,*N[i],fs=fs)
        return b,{}
    S=CFG['share']; g=652; b=room(0,-10,g,920,1230)+outside(1230,-10,g,920,380)+f'<path d="M1230,-10V920" stroke="#B98A57" stroke-width="16"/>'; fs=(29,37); q=.90 if S else 1
    for f,x,k,cx,n in zip(fn,(196,500,814,1430),(.78,.76,.72,.76),(190,590,980,1420),N): w=cardw(*n,fs); b+=f(x,g,k*q)+card(round(min(max(cx-w/2,24),1576-w)),g+76,w,*n,fs=fs)
    return b,{}
JOBS={'armlift':(armlift,['말린 어깨와 굽은 등,','늘리기보다 힘부터']),'roundmoves':(roundmoves,['라운드숄더,','집에서 하는 네 가지']),'midlife':(midlife,['40대, 50대 근력 운동,','일주일에 두 번부터'])}
