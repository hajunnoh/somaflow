"""허리디스크 신호, 겨울 걷기, 걸음 수, 아침 발바닥, 책상"""
from jobs2 import *
def leafshape(x,y,L,w,rot,c,v,lab=''):
    """잎 하나. (x,y)는 잎자루가 가지에 붙는 곳, rot=0이면 아래로 늘어진다"""
    st=''.join(f'<path d="M0,{t:.0f}Q{s*w*.18:.0f},{t+L*.02:.0f} {s*w*.36*math.sin(math.pi*min(1,(t-L*.16)/(L*.84))**.8):.0f},{t+L*.11:.0f}" fill="none" stroke="{v}" stroke-width="4" stroke-linecap="round"/>' for t in [L*(.34+.13*i) for i in range(4)] for s in (-1,1))
    return (f'<g transform="translate({x} {y}) rotate({rot})"><path d="M0,0Q{w*.06:.0f},{L*.1:.0f} 0,{L*.2:.0f}" fill="none" stroke="#8B7355" stroke-width="9" stroke-linecap="round"/><path d="M0,{L*.16:.0f}C{w*.62:.0f},{L*.34:.0f} {w*.56:.0f},{L*.74:.0f} 0,{L}C{-w*.56:.0f},{L*.74:.0f} {-w*.62:.0f},{L*.34:.0f} 0,{L*.16:.0f}Z" fill="{c}"/>'
            f'<path d="M0,{L*.16:.0f}L0,{L*.93:.0f}" stroke="{v}" stroke-width="5" stroke-linecap="round"/>{st}</g>')
def disc(P):   # 허리디스크: 저림 신호등을 나뭇잎 색으로
    W,H,fs=lay(P); C=[('#7E9F70','#A9C49B'),('#E2B64C','#F3D891'),('#C8694B','#E29A80')]
    c=[('저림이 허리 쪽으로 올라오면','조금 더 나아가기'),('저림이 그대로면','같은 양 이어 가기'),('저림이 더 아래로 내려가면','쉬고, 편한 자세로')]
    if P:
        b=ridge([(-40,1010),(260,960),(560,1000),(1040,940)],W,H,'#D5DFCD')+ridge([(-40,1110),(300,1080),(700,1110),(1040,1070)],W,H,'#C3D2B4')
        b+=f'<path d="{smooth([(96,-20),(120,180),(92,420),(124,700),(98,980),(120,1220)])}" fill="none" stroke="#8B7355" stroke-width="20" stroke-linecap="round"/>'
        for k,y in enumerate((130,500,870)): b+=leafshape([112,100,112][k],y,250,190,-62,*C[k])+card(392,y+30,cardw(*c[k],fs),*c[k],fs=fs)
        return b,{}
    b=ridge([(-40,640),(300,590),(760,620),(1200,560),(1640,590)],W,H,'#D5DFCD')+ridge([(-40,740),(400,700),(900,730),(1640,690)],W,H,'#C3D2B4')
    u=0 if CFG['share'] else 212; LL,WW=(300,232) if CFG['share'] else (430,330)
    b+=f'<path d="{smooth([(x,y-u) for x,y in [(-30,352),(260,372),(560,350),(860,366),(1180,338),(1480,352),(1640,330)]])}" fill="none" stroke="#8B7355" stroke-width="18" stroke-linecap="round"/>'
    for k,x in enumerate((270,800,1330)): b+=leafshape(x,[370,362,344][k]-u,LL,WW,[7,-5,6][k],*C[k]); w=cardw(*c[k],fs); b+=card(x-w//2+[-14,12,-14][k]*0,704,w,*c[k],fs=fs)
    return b,{}
def snowpine(x,y,s): return conifer(x,y,s,'#6F8D7A','#8B7355')+''.join(f'<path d="M{x},{y-s*t:.0f}L{x+s*w:.0f},{y-s*b:.0f}Q{x+s*w*.5:.0f},{y-s*(b+.045):.0f} {x},{y-s*(b+.02):.0f}Q{x-s*w*.5:.0f},{y-s*(b+.045):.0f} {x-s*w:.0f},{y-s*b:.0f}Z" fill="#FFFFFF" opacity=".92"/>' for w,t,b in ((.12,1.0,.80),(.13,.70,.53),(.15,.42,.26)))
def winter(P):   # 겨울: 해가 높은 오전 11시~오후 3시
    W,H,fs=lay(P); r=random.Random(13); ex=sky('#DCE8EE','#EEF2F1','#F7F6F0'); b=f'<rect y="-10" width="{W}" height="{H+20}" fill="url(#sky2)"/>'
    c=[('해가 높은 네 시간','오전 11시~오후 3시'),('옷은','가벼운 것을 여러 겹'),('얼어붙은 길에서는','보폭을 10~20% 작게'),('손은','주머니에서 빼 두기')]
    cx,cy,rx,ry=(500,560,440,400) if P else (1040,560,500,440)
    A=lambda d:(cx+rx*math.cos(math.radians(d)),cy-ry*math.sin(math.radians(d)))
    arc=lambda d0,d1:'M'+'L'.join(f'{A(d0+(d1-d0)*i/40)[0]:.1f},{A(d0+(d1-d0)*i/40)[1]:.1f}' for i in range(41))
    b+=f'<path d="{arc(172,8)}" fill="none" stroke="#C9B98A" stroke-width="5" stroke-dasharray="2 16" stroke-linecap="round"/><path d="{arc(118,62)}" fill="none" stroke="#F0C35A" stroke-width="22" stroke-linecap="round"/>'
    x,y=A(90); b+=f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{72 if P else 64}" fill="#F8DE9A" opacity=".55"/><circle cx="{x:.0f}" cy="{y:.0f}" r="{50 if P else 44}" fill="#F0B94A"/>'
    if P:
        b+=ridge([(-40,520),(160,470),(330,420),(520,480),(700,440),(860,470),(1040,430)],W,H,'#D3DEE0')+ridge([(-40,610),(260,570),(560,600),(820,560),(1040,590)],W,H,'#E3EAEA')+scatter(lambda a,d,s,_:snowpine(a,d,s),20,250,lambda x:640,5,110,150,[0],r)+scatter(lambda a,d,s,_:snowpine(a,d,s),770,985,lambda x:632,5,110,150,[0],r)+ridge([(-40,700),(300,670),(640,700),(1040,664)],W,H,'#F2F5F4')+ridge([(-40,860),(300,840),(700,866),(1040,836)],W,H,'#E6EDEE')
        w=cardw(*c[0],fs); b+=card(500-w//2,268,w,*c[0],fs=fs)
        for k,(x,y) in enumerate(((60,700),(400,866),(60,1032))): b+=card(x,y,cardw(*c[k+1],fs),*c[k+1],fs=fs)
        return b,{'extra':ex}
    b+=ridge([(-40,560),(260,520),(560,490),(820,520),(1060,470),(1300,430),(1460,460),(1640,410)],W,H,'#D3DEE0')+ridge([(-40,640),(300,600),(700,620),(1100,570),(1640,560)],W,H,'#E3EAEA')
    b+=scatter(lambda a,d,s,_:snowpine(a,d,s),40,420,lambda x:650,8,96,136,[0],r)+scatter(lambda a,d,s,_:snowpine(a,d,s),1330,1590,lambda x:612,7,96,136,[0],r)+ridge([(-40,690),(400,650),(900,672),(1640,630)],W,H,'#F2F5F4')+ridge([(-40,790),(500,770),(1000,790),(1640,760)],W,H,'#E3EBEC')
    w=cardw(*c[0],fs); b+=card(1040-w//2,236,w,*c[0],fs=fs)
    for k,x in enumerate((300,800,1300)): w=cardw(*c[k+1],fs); b+=card(x-w//2,704,w,*c[k+1],fs=fs)
    return b,{'extra':ex}
def steps(P):   # 하루 만 보: 처음 오르막이 가장 가파르다
    W,H,fs=lay(P); r=random.Random(17); c=[('2,000보','조금만 늘려도 크게 달라집니다'),('5,000~7,000보','여기부터 완만해집니다'),('만 보','꼭 채우지 않아도 됩니다')]
    if P:
        b='<circle cx="815" cy="120" r="58" fill="#F2DDA0" opacity=".9"/>'+ridge([(-40,470),(200,380),(330,300),(430,350),(560,280),(700,360),(1040,330)],W,H,'#C9D5C6')+ridge([(-40,640),(300,560),(640,520),(1040,500)],W,H,'#B5C7AB')
        pts=[(120,1050),(230,930),(340,790),(460,672),(600,604),(760,572),(910,552)]; top=[(-40,1120)]+pts+[(1040,540)]; st=[(120,1050),(600,604),(910,552)]; sd='BBA'; an=[(230,930),(600,604),(910,552)]; sd='RBA'
        b+=ridge(top,W,H,'#93AD8C')+scatter(round_,560,980,lambda x:1000,9,104,136,SAGE,r)+ridge([(-40,1130),(300,1100),(700,1118),(1040,1090)],W,H,'#BDCDA2')
    else:
        b='<circle cx="1180" cy="150" r="62" fill="#F2DDA0" opacity=".9"/>'+ridge([(-40,560),(300,470),(520,380),(640,330),(740,372),(860,300),(990,360),(1300,330),(1640,300)],W,H,'#C9D5C6')+ridge([(-40,680),(300,600),(800,500),(1300,440),(1640,420)],W,H,'#B5C7AB')
        pts=[(170,772),(300,712),(430,620),(570,520),(730,448),(960,414),(1200,396),(1440,384)]; st=[(170,772),(960,414),(1440,384)]; an=[(400,642),(960,414),(1440,384)]; sd='RBA'
        b+=ridge([(-40,830)]+pts+[(1640,376)],W,H,'#93AD8C')+scatter(conifer,1180,1590,lambda x:396,0,60,90,PINE,r)+scatter(round_,980,1590,lambda x:776,13,84,116,SAGE,r)+ridge([(-40,850),(400,806),(900,820),(1640,790)],W,H,'#BDCDA2')
    b+=rail(pts)+''.join(stop(*p,start=(i==0)) for i,p in enumerate(st))
    return b+place(P,an,c,sd,pts,fs,stops=st),{}
def window(x,y,w,h,scene,f=16):
    """창밖 풍경. scene은 0..w, 0..h 좌표로 그린 그림"""
    return (f'<rect x="{x-f}" y="{y-f}" width="{w+2*f}" height="{h+2*f}" rx="10" fill="#C9A57A"/><clipPath id="wn"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="4"/></clipPath><g clip-path="url(#wn)"><g transform="translate({x} {y})">{scene}</g></g>'
            f'<rect x="{x+w/2-f*.3:.0f}" y="{y}" width="{f*.6:.0f}" height="{h}" fill="#C9A57A"/><rect x="{x-f*1.8:.0f}" y="{y+h+f*.6:.0f}" width="{w+f*3.6:.0f}" height="{f*1.1:.0f}" rx="5" fill="#B48C5E"/>')
def view(w,h,dawn,r):
    s=f'<rect width="{w}" height="{h}" fill="{"#FBE3BE" if dawn else "#E3EDE6"}"/>'
    s+=f'<circle cx="{w*.70:.0f}" cy="{h*.52:.0f}" r="{h*.24:.0f}" fill="#F6C98A" opacity=".6"/><circle cx="{w*.70:.0f}" cy="{h*.52:.0f}" r="{h*.15:.0f}" fill="#F0A95B"/>' if dawn else f'<circle cx="{w*.80:.0f}" cy="{h*.20:.0f}" r="{h*.09:.0f}" fill="#F3DFA2"/>'
    R=lambda ys,c:ridge([(w*i/(len(ys)-1),h*y) for i,y in enumerate(ys)],w,h,c)
    s+=R([.62,.50,.34,.44,.30,.46,.58,.54],'#C3D0C0' if not dawn else '#D9C7A8')+R([.72,.66,.60,.64,.60,.66,.62],'#A3BA9A' if not dawn else '#BDBB92')+R([.86,.80,.84,.78,.82],'#B4C89A')
    return s+scatter(conifer,w*.06,w*.40,lambda x:h*.86,6,h*.24,h*.34,PINE,r)+scatter(round_,w*.58,w*.95,lambda x:h*.90,5,h*.24,h*.32,SAGE,r)
def plant(x,y,s):
    def lf(rot,L,c): return f'<path transform="translate({x} {y-s*.4:.0f}) rotate({rot})" d="M0,0C{s*.20:.0f},{-L*.35:.0f} {s*.17:.0f},{-L*.75:.0f} 0,{-L:.0f}C{-s*.17:.0f},{-L*.75:.0f} {-s*.20:.0f},{-L*.35:.0f} 0,0Z" fill="{c}"/>'
    return lf(-44,s*.86,'#8FAE7E')+lf(42,s*.90,'#8FAE7E')+lf(-20,s*1.06,'#6F9164')+lf(19,s*1.10,'#7E9F70')+lf(0,s*1.16,'#5F7F62')+f'<path d="M{x-s*.28:.0f},{y-s*.44:.0f}H{x+s*.28:.0f}L{x+s*.20:.0f},{y}H{x-s*.20:.0f}Z" fill="#C98A5E"/>'
def room(P,wall='#F5EDDC',floor='#E3CFAE',f=0):
    W,H,_=lay(P); f=f or (700 if P else 690); return f'<rect y="-10" width="{W}" height="{H+20}" fill="{wall}"/><rect y="{f}" width="{W}" height="{H-f+10}" fill="{floor}"/><rect y="{f}" width="{W}" height="10" fill="#D2B98F"/>'
def column(P,cards,fs,x,y0,gap):
    h=fs[0]*1.28+fs[1]*1.22+36; return ''.join(card(x,round(y0+i*(h+gap)),max(cardw(*k,fs) for k in cards),*k,fs=fs) for i,k in enumerate(cards))
def plantar(P):   # 족저근막염: 일어나기 전 2분
    W,H,fs=lay(P); r=random.Random(3); c=[('하나','아픈 발을 반대쪽 무릎 위에'),('둘','발가락을 발등 쪽으로 10초'),('셋','열 번 하고 첫발 딛기')]; b=room(P,f=630 if P else 690)
    def bed(x,y,w,h): return (f'<rect x="{x+w-26}" y="{y-h*1.25:.0f}" width="26" height="{h*2.05:.0f}" rx="12" fill="#A9794A"/><rect x="{x}" y="{y+h*.42:.0f}" width="{w}" height="{h*.30:.0f}" rx="10" fill="#B98A5A"/><rect x="{x+18}" y="{y+h*.68:.0f}" width="20" height="{h*.26:.0f}" fill="#A9794A"/>'
        f'<rect x="{x+6}" y="{y-h*.02:.0f}" width="{w-30}" height="{h*.50:.0f}" rx="26" fill="#FFFDF6"/><rect x="{x+w*.70:.0f}" y="{y-h*.34:.0f}" width="{w*.24:.0f}" height="{h*.42:.0f}" rx="30" fill="#FFFFFF"/><rect x="{x+w*.70:.0f}" y="{y-h*.34:.0f}" width="{w*.24:.0f}" height="{h*.42:.0f}" rx="30" fill="#EDE4D2" opacity=".6"/>'
        f'<path d="M{x+w*.22:.0f},{y-h*.10:.0f}Q{x+w*.45:.0f},{y-h*.26:.0f} {x+w*.68:.0f},{y-h*.06:.0f}L{x+w*.70:.0f},{y+h*.50:.0f}Q{x+w*.45:.0f},{y+h*.60:.0f} {x+w*.20:.0f},{y+h*.50:.0f}Z" fill="#9DB890"/><path d="M{x+w*.22:.0f},{y-h*.10:.0f}Q{x+w*.45:.0f},{y-h*.26:.0f} {x+w*.68:.0f},{y-h*.06:.0f}L{x+w*.685:.0f},{y+h*.10:.0f}Q{x+w*.45:.0f},{y-h*.10:.0f} {x+w*.215:.0f},{y+h*.06:.0f}Z" fill="#B7CCA9"/>')
    def slip(x,y,s): return ''.join(f'<ellipse cx="{x+k*s*.62:.0f}" cy="{y}" rx="{s*.30:.0f}" ry="{s*.13:.0f}" fill="#8A6D4A"/><path d="M{x+k*s*.62-s*.30:.0f},{y-s*.02:.0f}Q{x+k*s*.62-s*.16:.0f},{y-s*.26:.0f} {x+k*s*.62+s*.06:.0f},{y-s*.09:.0f}Q{x+k*s*.62-s*.06:.0f},{y+s*.02:.0f} {x+k*s*.62-s*.30:.0f},{y-s*.02:.0f}Z" fill="#CC9A66"/>' for k in (0,1))
    if P: return b+window(150,60,640,300,view(640,300,True,r))+bed(130,490,760,150)+slip(54,676,92)+column(P,c,fs,110,724,18),{}
    return b+window(880,110,540,300,view(540,300,True,r))+bed(850,600,680,170)+slip(730,792,100)+column(P,c,fs,78,362,22),{}
def desk(P):   # 목과 어깨: 책상에서 바로 하는 네 가지
    W,H,fs=lay(P); r=random.Random(6); c=[('하나','일어나 잠깐 걷기'),('둘','어깨 뒤로 크게 돌리기'),('셋','고개 천천히 돌리기'),('넷','길게 내쉬기')]; b=room(P,floor='#DCC7A3')
    def table(x,y,w,h): return (f'<rect x="{x}" y="{y}" width="{w}" height="20" rx="6" fill="#B98A5A"/><rect x="{x+30}" y="{y+20}" width="16" height="{h}" fill="#A9794A"/><rect x="{x+w-46}" y="{y+20}" width="16" height="{h}" fill="#A9794A"/>'
        f'<rect x="{x+w*.34:.0f}" y="{y-118}" width="190" height="112" rx="9" fill="#5C5348"/><rect x="{x+w*.34+9:.0f}" y="{y-109}" width="172" height="92" rx="4" fill="#DDE6D9"/><rect x="{x+w*.34-26:.0f}" y="{y-8}" width="242" height="9" rx="4" fill="#7B7164"/>'
        f'<path d="M{x+w*.76:.0f},{y-52}h46v36q0,16 -16,16h-14q-16,0 -16,-16z" fill="#FFFDF6"/><path d="M{x+w*.76+46:.0f},{y-44}q20,2 18,18q-3,14 -20,14" fill="none" stroke="#FFFDF6" stroke-width="7"/>')
    if P:
        b=room(P,floor='#DCC7A3',f=770)+window(120,66,760,380,view(760,380,False,r))+table(110,690,780,120)+plant(210,690,120); w=[cardw(*x,fs) for x in c]
        return b+''.join(card([48,952-w[1],48,952-w[3]][k],[858,858,1016,1016][k],w[k],*c[k],fs=fs) for k in range(4)),{}
    return b+window(860,96,620,320,view(620,320,False,r))+table(790,640,760,150)+plant(880,640,104)+column(P,c,fs,78,316,12),{}
JOBS={'barefoot':(barefoot,['맨발걷기, 발이 땅을','다시 배우는 시간']),'disc':(disc,['튀어나온 디스크도','줄어들 수 있습니다']),'winter':(winter,['겨울에도 하루 한 번은','해를 보러 나가세요']),'steps':(steps,['하루 만 보, 꼭 채우지','않아도 괜찮습니다']),
 'plantar':(plantar,['아침 첫발이 아프다면','일어나기 전 2분부터']),'desk':(desk,['풀어도 다시 뭉치는','목과 어깨라면'])}
