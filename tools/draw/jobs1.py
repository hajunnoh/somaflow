"""맨발걷기, 하산, 새해 계획, 수술 뒤 네 단계"""
from scenes import *
def blob(top,bot,fill): return f'<path d="{smooth(top)}L{bot[-1][0]},{bot[-1][1]}L'+smooth(bot[::-1])[1:]+f'Z" fill="{fill}"/>'
def path_band(pts,w,c,edge): d=smooth(pts); return f'<path d="{d}" fill="none" stroke="{edge}" stroke-width="{w+10}" stroke-linecap="round"/><path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round"/>'
def along(pts,n,t0=.03,t1=.97):
    """길을 따라 고르게 n개의 (x,y,각도)"""
    dens=[]
    for i in range(len(pts)-1):
        p0=pts[i-1] if i else pts[0]; p1,p2=pts[i],pts[i+1]; p3=pts[i+2] if i+2<len(pts) else p2
        c1=(p1[0]+(p2[0]-p0[0])/6,p1[1]+(p2[1]-p0[1])/6); c2=(p2[0]-(p3[0]-p1[0])/6,p2[1]-(p3[1]-p1[1])/6)
        for k in range(40):
            t=k/40; u=1-t; dens.append((u**3*p1[0]+3*u*u*t*c1[0]+3*u*t*t*c2[0]+t**3*p2[0],u**3*p1[1]+3*u*u*t*c1[1]+3*u*t*t*c2[1]+t**3*p2[1]))
    dens.append(pts[-1]); L=[0]
    for a,b in zip(dens,dens[1:]): L.append(L[-1]+math.dist(a,b))
    out=[]
    for k in range(n):
        g=L[-1]*(t0+(t1-t0)*k/(n-1)); j=next(i for i,v in enumerate(L) if v>=g); a,b=dens[max(0,j-1)],dens[min(len(dens)-1,j+1)]
        out.append((dens[j][0],dens[j][1],math.degrees(math.atan2(b[1]-a[1],b[0]-a[0]))))
    return out
def foot(x,y,a,s,left,c='#7E5735'):
    """발가락이 진행 방향을 보는 발자국: 뒤꿈치, 발 앞쪽, 발가락 다섯"""
    m=-1 if left else 1
    o=f'<g transform="translate({x:.1f} {y:.1f}) rotate({a+90:.1f}) scale({m*s:.2f} {s:.2f})" fill="{c}" opacity=".8"><path d="M-10,-9C-13,1 -6,8 -7,17C-8,29 9,29 8,17C7,8 14,2 12,-8C10,-17 -7,-18 -10,-9Z"/>'
    for cx,cy,r in ((-8,-23,5.2),(.2,-26,3.9),(6.6,-24.6,3.4),(11.6,-20.6,3),(15.2,-15.4,2.6)): o+=f'<circle cx="{cx}" cy="{cy}" r="{r}"/>'
    return o+'</g>'
def barefoot(P):
    b,e=steps4(P,[('첫째 주','고운 흙길 10분'),('둘째 주','15분'),('셋째 주','20분'),('넷째 주','완만한 오르막')],SP,SL,seed=4,m=54)
    pts=PR if P else LR; old=rail(pts); assert old in b
    band=path_band(pts,66,'#D8B78C','#E9D7B6'); n=13 if P else 13
    fs=''.join(foot(x+math.cos(math.radians(a+90))*(15 if k%2 else -15),y+math.sin(math.radians(a+90))*(15 if k%2 else -15),a,1.0,k%2==0) for k,(x,y,a) in enumerate(along(pts,n)) if all(math.dist((x,y),q)>46 for q in (PS if P else LS)))
    return b.replace(old,band+fs),e
def stairs(x,y,n,w,h,c='#CDBFA4',e='#B9A987'):
    """왼쪽 위에서 오른쪽 아래로 내려오는 계단"""
    return ''.join(f'<rect x="{x+i*w}" y="{y-(n-i)*h}" width="{w+1}" height="{(n-i)*h}" fill="{c}"/><rect x="{x+i*w}" y="{y-(n-i)*h}" width="{w+1}" height="5" fill="{e}"/>' for i in range(n))
def pack(x,y,s):
    return (f'<g stroke="#8A6D4A" stroke-width="{s*.05:.1f}" stroke-linecap="round"><line x1="{x+s*.62:.0f}" y1="{y}" x2="{x+s*.50:.0f}" y2="{y-s*1.25:.0f}"/><line x1="{x+s*.84:.0f}" y1="{y}" x2="{x+s*.72:.0f}" y2="{y-s*1.25:.0f}"/></g>'
            f'<rect x="{x-s*.34:.0f}" y="{y-s*.92:.0f}" width="{s*.72:.0f}" height="{s*.92:.0f}" rx="{s*.2:.0f}" fill="#B5542F"/><rect x="{x-s*.34:.0f}" y="{y-s*.92:.0f}" width="{s*.72:.0f}" height="{s*.36:.0f}" rx="{s*.16:.0f}" fill="#CC6B41"/><rect x="{x-s*.22:.0f}" y="{y-s*.40:.0f}" width="{s*.48:.0f}" height="{s*.27:.0f}" rx="{s*.06:.0f}" fill="#CC6B41"/>')
def downhill(P):
    deco=(lambda P: stairs(36,1064,5,30,20)+pack(800,332,74)) if P else (lambda P: stairs(30,792,5,24,17)+pack(1462,318,62))
    return steps4(P,[('첫째 주','계단 두 층 내려오기'),('둘째 주','한 발로 버티며 내리기'),('셋째 주','짧은 내리막 걷기'),('넷째 주','배낭 메고 한 시간')],SP,SL,deco)
def newyear(P):
    W,H,fs=lay(P); r=random.Random(9); st=PS if P else LS
    ex=sky('#F6D9B0','#FBE9C9','#FCF3DE'); b=f'<rect y="-10" width="{W}" height="{H+20}" fill="url(#sky2)"/>'
    if P:
        b+='<circle cx="640" cy="292" r="104" fill="#F5C98A" opacity=".55"/><circle cx="640" cy="292" r="72" fill="#EFA95C"/>'
        b+=ridge([(-40,330),(150,262),(320,230),(470,300),(700,330),(860,290),(1040,320)],W,H,'#D9C7A8')+ridge([(-40,430),(240,372),(520,392),(760,372),(1040,400)],W,H,'#C2BE97')+ridge([(-40,610),(260,560),(560,560),(820,520),(1040,540)],W,H,'#A6B487')+ridge([(-40,790),(260,745),(560,770),(840,735),(1040,750)],W,H,'#B5C191')+ridge([(-40,960),(260,940),(560,962),(1040,930)],W,H,'#C8CF9F')
        b+=''.join(grass(x,424+(k%3)*4,54+(k*17)%16) for k,x in enumerate(range(800,985,36)))+scatter(round_,24,200,lambda x:800,5,92,120,SAGE,r)+scatter(conifer,800,985,lambda x:600,7,88,120,PINE,r)+scatter(round_,800,985,lambda x:1010,5,104,130,SAGE,r)
    else:
        b+='<circle cx="1130" cy="330" r="120" fill="#F5C98A" opacity=".5"/><circle cx="1130" cy="330" r="82" fill="#EFA95C"/>'
        b+=ridge([(-40,520),(300,470),(620,440),(860,420),(1100,372),(1260,262),(1420,230),(1540,280),(1640,300)],W,H,'#D9C7A8')+ridge([(-40,600),(300,560),(700,520),(1050,430),(1330,330),(1500,318),(1640,330)],W,H,'#C2BE97')+ridge([(-40,680),(360,640),(760,590),(1100,540),(1400,500),(1640,520)],W,H,'#A6B487')+ridge([(-40,750),(420,715),(760,690),(1100,650),(1640,640)],W,H,'#B5C191')+ridge([(-40,810),(300,792),(760,790),(1200,790),(1640,765)],W,H,'#C8CF9F')
        b+=''.join(grass(x,342+(k%3)*3,40+(k*13)%12) for k,x in enumerate(range(1450,1590,26)))+scatter(conifer,1080,1360,lambda x:560,10,70,100,PINE,r)+scatter(round_,330,520,lambda x:812,5,66,86,SAGE,r)+scatter(round_,1200,1580,lambda x:816,8,70,94,SAGE,r)
    b+=rail(PR if P else LR)+''.join(stop(*p,start=(i==0)) for i,p in enumerate(st))
    c=[('1주차','10분 걷기'),('2주차','앉았다 일어서기'),('3주차','15분 걷기'),('4주차','숲길에서 50분')]
    return b+place(P,st,c,SP if P else SL,PR if P else LR,fs,keep=[(520,180,760,372)] if P else []),{'extra':ex}
def crossing(P,cards,stones_n=1,hosp=False):
    """왼쪽(아래) 둑에서 징검다리를 건너 숲으로"""
    W,H,fs=lay(P); r=random.Random(12); b=hills(P,r)
    if P:
        b+=scatter(conifer,20,250,lambda x:404,8,72,106,FAR,r)+scatter(conifer,730,985,lambda x:556,11,92,130,PINE,r)+scatter(round_,20,230,lambda x:640,6,96,124,SAGE,r)
        b+=blob([(-40,742),(260,722),(600,742),(1040,716)],[(-40,1068),(280,1044),(640,1066),(1040,1036)],'#B9D2D3')
        for y,x0,x1 in ((800,60,150),(862,830,950),(930,40,120),(985,760,880),(1012,420,520)): b+=f'<path d="M{x0},{y}q{(x1-x0)/4:.0f},-9 {(x1-x0)/2:.0f},0t{(x1-x0)/2:.0f},0" fill="none" stroke="#FFFFFF" stroke-width="5" stroke-linecap="round" opacity=".7"/>'
        b+=ridge([(-40,1080),(280,1056),(640,1078),(1040,1048)],W,H,'#BDCDA2')
        sp=[(300,1040),(400,972),(500,908),(590,846),(650,782)]; b+=stones(sp,62,26)
    else:
        b+=scatter(conifer,1430,1600,lambda x:330,7,58,86,FAR,r)+scatter(conifer,1130,1340,lambda x:520,12,76,110,PINE,r)+scatter(round_,1340,1585,lambda x:690,8,74,100,SAGE,r)
        b+=blob([(-40,812),(300,760),(620,690),(900,640),(1120,640),(1400,720),(1640,740)],[(-40,960),(300,910),(700,860),(1040,800),(1300,830),(1640,900)],'#B9D2D3')
        b+=f'<path d="M-40,790C200,770 380,740 470,790C520,830 420,930 380,960L-40,960Z" fill="#BDCDA2"/>'
        for y,x0,x1 in ((742,560,640),(800,900,980),(700,1050,1130),(832,640,720),(780,1330,1400)): b+=f'<path d="M{x0},{y}q{(x1-x0)/4:.0f},-7 {(x1-x0)/2:.0f},0t{(x1-x0)/2:.0f},0" fill="none" stroke="#FFFFFF" stroke-width="4" stroke-linecap="round" opacity=".7"/>'
        sp=[(500,800),(610,768),(720,736),(830,704),(940,676)]; b+=stones(sp,50,20)
    return b,sp
def injury(P):
    W,H,fs=lay(P); c=[('1단계','출발선 맞추기'),('2단계','일상 동작 되찾기'),('3단계','좌우 힘 차이 줄이기'),('4단계','하고 싶던 운동으로')]
    b,sp=crossing(P,c)
    if P: st=[(210,1100),(450,940),(650,782),(705,340)]; tr=[(650,782),(560,660),(500,560),(640,450),(705,340)]; sd='RLRL'; pad=(64,34)
    else: st=[(330,822),(664,752),(940,676),(1390,318)]; tr=[(940,676),(1080,590),(1230,520),(1300,410),(1390,318)]; sd='AAAR'; pad=(52,26)
    b+=rail(tr).replace(LINE,'#C9A57A')+stop(*st[0],start=True)+stop(*st[3])
    if not P: b+=round_(70,846,92,'#8FAE7E')+round_(150,862,74,'#7E9F70')
    keep=[(x-pad[0],y-pad[1],x+pad[0],y+pad[1]) for x,y in sp]
    return b+place(P,st,c,sd,tr,fs,keep=keep,stops=[st[0],st[3]]),{}
JOBS={'shoulder':(shoulder,['오십견 운동,','어깨의 계절에 맞추세요']),'downhill':(downhill,['하산할 때 무릎이 아프다면','내려오는 힘부터 기르세요']),
 'barefoot':(barefoot,['맨발걷기, 발이 땅을','다시 배우는 시간']),'newyear':(newyear,['새해 운동, 결심보다','자리를 먼저 정하세요']),'injury':(injury,['치료는 끝났는데','몸이 예전 같지 않다면'])}
