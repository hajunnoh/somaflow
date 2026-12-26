"""협착증 걷기, 하루의 빛과 잠, 발목과 땅"""
from jobs1 import *
def stenosis(P):   # 협착증: 걷고, 저리기 전에 앉고, 다시 걷기
    W,H,_=lay(P); fs=(34,44) if P else (29,40); r=random.Random(21); b=hills(P,r)
    if P:
        b+=scatter(conifer,20,250,lambda x:402,8,70,104,FAR,r)+scatter(conifer,800,985,lambda x:560,7,90,126,PINE,r)+scatter(round_,24,190,lambda x:800,5,92,120,SAGE,r)+scatter(round_,820,985,lambda x:1010,4,104,130,SAGE,r)
        pts=[(170,1060),(440,1032),(700,930),(560,800),(300,690),(420,560),(700,470),(620,340),(420,270)]; bn=[(740,900),(260,665)]; st=[(170,1060),(420,270)]; an=[(440,1032),(740,900),(560,800),(260,665),(700,470)]; sd='BRARL'; bs=124
    else:
        b+=scatter(conifer,1440,1600,lambda x:330,6,56,84,FAR,r)+scatter(conifer,1150,1340,lambda x:520,10,74,108,PINE,r)+scatter(round_,1330,1590,lambda x:690,8,72,100,SAGE,r)+scatter(round_,60,220,lambda x:690,5,60,80,SAGE,r)
        pts=[(120,752),(330,726),(545,712),(760,724),(990,694),(1220,640),(1430,560)]; bn=[(545,694),(990,676)]; st=[(120,752),(1430,560)]; an=[(330,726),(545,694),(768,722),(990,676),(1220,640)]; sd='BABAB'; bs=112
    b+=rail(pts)+''.join(bench(x,y,bs) for x,y in bn)+stop(*st[0],start=True)+stop(*st[1])
    c=[('첫 번째','5분 걷기'),('저리기 전에','앉아서 1~2분'),('두 번째','5분 걷기'),('저리기 전에','앉아서 1~2분'),('세 번째','5분 걷기')]
    keep=[(x-bs*.6,y-bs*.7,x+bs*.6,y+6) for x,y in bn]
    return b+place(P,an,c,sd,pts,fs,keep=keep,stops=st),{}
def sleep(P):
    W,H,fs=lay(P); r=random.Random(5); c=[('일어나 한 시간 안에','밖에서 10분'),('낮','커피는 점심까지만'),('해가 진 뒤','집 안의 불 낮추기'),('잠자리','졸릴 때 눕기')]
    if P:
        ex=''; b=''; tops=[('#F8D7AE','#FCEFD3'),('#D6E8E4','#EEF4EA'),('#E6AE84','#F1D3B0'),('#2C3E50','#4A6070')]; g=[('#D9C39A','#B9C592'),('#AFC7A2','#8FB083'),('#A98C78','#8E7F6C'),('#33494F','#283B42')]
        for k in range(4):
            y=k*300; ex+=f'<linearGradient id="s{k}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{tops[k][0]}"/><stop offset="1" stop-color="{tops[k][1]}"/></linearGradient>'
            b+=f'<clipPath id="b{k}"><rect y="{y}" width="{W}" height="300"/></clipPath><g clip-path="url(#b{k})"><rect y="{y}" width="{W}" height="301" fill="url(#s{k})"/>'
            if k==0: b+=f'<circle cx="230" cy="{y+196}" r="104" fill="#F7CF93" opacity=".6"/><circle cx="230" cy="{y+196}" r="66" fill="#F0A95B"/>'
            if k==1: b+=f'<circle cx="800" cy="{y+82}" r="46" fill="#F6E0A0"/>'
            if k==2: b+=f'<circle cx="150" cy="{y+222}" r="60" fill="#D9713F"/>'
            if k==3: b+=stars([(90,y+60,4),(190,y+36,3),(330,y+92,3.5),(560,y+40,3),(780,y+44,3),(960,y+190,3)])+moon(892,y+104,44,idn='mp')
            b+=ridge([(-40,y+232),(200,y+208),(520,y+236),(800,y+204),(1040,y+222)],W,y+340,g[k][0])+ridge([(-40,y+270),(300,y+256),(700,y+274),(1040,y+252)],W,y+340,g[k][1])
            if k==0: b+=scatter(round_,700,960,lambda x:y+276,6,70,96,['#8FAE7E','#7E9F70'],r)
            if k==1: b+=scatter(round_,640,960,lambda x:y+276,7,86,118,SAGE,r)
            if k==2: b+=house(880,y+276,146)
            if k==3: b+=tent(330,y+278,120)+scatter(conifer,40,210,lambda x:y+282,5,90,120,['#1F3036','#26393F'],r)
            b+='</g>'; w=cardw(*c[k],fs); x=[430,90,268,420][k]; b+=card(x,y+76,w,*c[k],fs=fs)
        return b,{'extra':ex}
    ex=('<linearGradient id="day" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#F7D3A8"/><stop offset="0.12" stop-color="#FADFBC"/><stop offset="0.26" stop-color="#FAECD6"/><stop offset="0.4" stop-color="#F0F2E7"/><stop offset="0.5" stop-color="#F1EBDB"/><stop offset="0.6" stop-color="#F2D6B5"/><stop offset="0.69" stop-color="#DFAE92"/><stop offset="0.77" stop-color="#B29299"/><stop offset="0.85" stop-color="#747A8E"/><stop offset="0.92" stop-color="#485B70"/><stop offset="1" stop-color="#2C3E50"/></linearGradient>'
        '<linearGradient id="nt" x1="0" y1="0" x2="1" y2="0"><stop offset=".58" stop-color="#22323E" stop-opacity="0"/><stop offset=".74" stop-color="#5A3F3A" stop-opacity=".28"/><stop offset=".86" stop-color="#22323E" stop-opacity=".72"/><stop offset="1" stop-color="#1B2A35" stop-opacity=".84"/></linearGradient>')
    b=f'<rect y="-10" width="{W}" height="{H+20}" fill="url(#day)"/>'
    if not CFG['share']: b+='<path d="M170,470C330,190 560,110 700,110C880,110 1040,220 1130,440" fill="none" stroke="#D9A441" stroke-width="5" stroke-dasharray="2 16" stroke-linecap="round" opacity=".8"/>'
    b+='<circle cx="170" cy="470" r="110" fill="#F7CF93" opacity=".55"/><circle cx="170" cy="470" r="72" fill="#F0A95B"/>'+(f'<circle cx="{905 if CFG["share"] else 700}" cy="112" r="52" fill="#F3D98F"/>')+'<circle cx="1130" cy="446" r="66" fill="#D9713F"/>'
    b+=stars([(1320,120,4),(1290,230,3),(1400,300,3),(1500,90,3.5),(1560,220,4),(1540,340,3),(1360,60,3)])+moon(1436,170,50)
    b+=ridge([(-40,520),(200,482),(460,470),(700,500),(960,452),(1160,470),(1360,430),(1640,480)],W,H,'#C6D2B8')+ridge([(-40,590),(260,560),(620,580),(960,540),(1300,560),(1640,536)],W,H,'#A9BF93')+ridge([(-40,660),(300,630),(760,652),(1200,624),(1640,640)],W,H,'#BDCDA2')
    b+=scatter(round_,470,760,lambda x:664,9,76,108,SAGE,r)+scatter(conifer,60,220,lambda x:612,6,64,92,FAR,r)
    b+=f'<path d="{smooth([(-40,520),(200,482),(460,470),(700,500),(960,452),(1160,470),(1360,430),(1640,480)])}L1640,940L-40,940Z" fill="url(#nt)"/>'+house(1020,662,122)+scatter(conifer,1220,1330,lambda x:660,5,86,120,['#1F3036','#26393F','#2B4147'],r)+scatter(conifer,1520,1600,lambda x:664,4,80,116,['#1F3036','#26393F'],r)+tent(1432,668,116)
    xs=[200,592,1010,1400]
    for k in range(4): w=cardw(*c[k],fs); b+=card(xs[k]-w//2,716,w,*c[k],fs=fs)
    return b,{'extra':ex}
def ankle(P):   # 발목: 평평한 길, 잔디밭, 고운 흙길, 낮은 산길
    W,H,fs=lay(P); r=random.Random(8); c=[('30분 걸어도 붓지 않게','평평한 길'),('방향을 바꿔 가며','잔디밭'),('앞을 보며 30분','고운 흙길'),('내려올 때는 짧은 걸음','낮은 산길')]
    def lamp(x,y,s): return f'<rect x="{x-3}" y="{y-s}" width="6" height="{s}" fill="#8C8577"/><path d="M{x},{y-s}q{s*.18:.0f},-{s*.12:.0f} {s*.3:.0f},0" fill="none" stroke="#8C8577" stroke-width="6" stroke-linecap="round"/><circle cx="{x+s*.3:.0f}" cy="{y-s+6:.0f}" r="9" fill="#F3D98F"/>'
    def blades(x0,x1,yf,s): return ''.join(f'<path d="M{x},{yf(x)+4:.0f}l{-4+(x*7)%9},{-s-(x*3)%8}" stroke="#6F9164" stroke-width="4" stroke-linecap="round"/>' for x in range(x0,x1,17))
    def pebble(x0,x1,y0,y1,n,cols): return ''.join(f'<ellipse cx="{r.uniform(x0,x1):.0f}" cy="{r.uniform(y0,y1):.0f}" rx="{r.uniform(5,13):.0f}" ry="{r.uniform(3,8):.0f}" fill="{r.choice(cols)}"/>' for _ in range(n))
    def rock(x,y,s): return f'<path d="M{x-s},{y+6}Q{x-s*.9:.0f},{y-s*.7:.0f} {x-s*.2:.0f},{y-s*.8:.0f}Q{x+s*.7:.0f},{y-s*.8:.0f} {x+s},{y+6}Z" fill="#A9A294"/><path d="M{x-s*.6:.0f},{y-s*.3:.0f}Q{x-s*.3:.0f},{y-s*.72:.0f} {x+s*.2:.0f},{y-s*.66:.0f}" fill="none" stroke="#C6C0B2" stroke-width="5" stroke-linecap="round"/>'
    if P:
        b=''; skyc=['#EEF1E8','#E8EFE3','#E2EADD','#DCE6D8']; w=[cardw(*x,fs) for x in c]
        for k in range(4):
            y=k*300; g=y+226; b+=f'<clipPath id="b{k}"><rect y="{y}" width="{W}" height="300"/></clipPath><g clip-path="url(#b{k})"><rect y="{y}" width="{W}" height="301" fill="{skyc[k]}"/>'
            if k==0: b+=ridge([(-40,y+190),(300,y+170),(700,y+186),(1040,y+166)],W,y+320,'#D9E0CF')+''.join(building(x,g,a,h) for x,a,h in ((610,70,120),(692,58,84),(850,80,140)))+f'<rect y="{g}" width="{W}" height="80" fill="#CFC8BB"/><rect y="{g}" width="{W}" height="9" fill="#B5AD9E"/>'+''.join(f'<rect x="{x}" y="{g+38}" width="60" height="7" rx="3" fill="#EFEAE0"/>' for x in range(20,1000,120))+lamp(545,g,150)+lamp(950,g,150)
            if k==1: b+=ridge([(-40,y+180),(300,y+160),(700,y+176),(1040,y+150)],W,y+320,'#C9D7BA')+scatter(round_,40,300,lambda x:g+4,7,96,132,SAGE,r)+f'<path d="{smooth([(-40,g+4),(250,g-6),(520,g+6),(800,g-6),(1040,g+4)])}L1040,{y+320}L-40,{y+320}Z" fill="#A9C088"/>'+blades(6,1000,lambda x:g,16)
            if k==2: b+=ridge([(-40,y+170),(300,y+140),(700,y+160),(1040,y+130)],W,y+320,'#AFC2A8')+scatter(conifer,640,985,lambda x:g+4,10,110,150,PINE,r)+f'<path d="{smooth([(-40,g),(140,g-8),(330,g+8),(540,g-6),(720,g+8),(880,g-4),(1040,g+6)])}L1040,{y+320}L-40,{y+320}Z" fill="#D3B187"/>'+pebble(10,990,g+18,g+64,30,['#BF9A6C','#E3C9A4','#B58F61'])
            if k==3: b+=rocks([(-40,y+150),(120,y+90),(220,y+36),(310,y+92),(420,y+60),(560,y+150),(1040,y+170)],W,y+320,'#C3D0C0',[f'M220,{y+10}Q284,{y+60} 280,{y+140}Q254,{y+160} 236,{y+118}Q214,{y+140} 202,{y+100}Z'],'rk')+f'<path d="{smooth([(-40,g+30),(200,g+22),(420,g-14),(640,g-44),(840,g-96),(1040,g-130)])}L1040,{y+320}L-40,{y+320}Z" fill="#B99870"/>'+conifer(700,g-52,130,'#5F7F62')+conifer(800,g-84,150,'#54745A')+conifer(905,g-108,124,'#668868')+pebble(10,990,g+34,g+70,22,['#A17F57','#CDB089'])+rock(560,g-26,34)+rock(330,g+4,24)
            x=[60,440,60,60][k]; b+='</g>'+card(x,y+[44,44,40,34][k],w[k],*c[k],fs=fs)
        return b,{}
    b=ridge([(-40,470),(300,440),(620,420),(860,380),(1100,320),(1210,190),(1290,118),(1360,176),(1430,104),(1510,60),(1640,150)],W,H,'#CBD6C6')+ridge([(-40,560),(300,520),(700,510),(1040,450),(1300,360),(1640,300)],W,H,'#B5C7AB')
    b+=''.join(building(x,642,w,h) for x,w,h in ((40,62,150),(112,54,104),(214,70,176),(296,50,96)))+scatter(round_,430,790,lambda x:640,10,96,136,SAGE,r)+scatter(conifer,850,1210,lambda x:630,14,110,156,PINE,r)+scatter(conifer,1260,1590,lambda x:640-(x-1200)*.52,9,96,140,['#54745A','#5F7F62'],r)
    b+='<rect x="-10" y="640" width="412" height="280" fill="#CFC8BB"/><rect x="-10" y="640" width="412" height="10" fill="#B5AD9E"/>'+''.join(f'<rect x="{x}" y="676" width="52" height="7" rx="3" fill="#EFEAE0"/>' for x in range(14,380,96))+lamp(180,642,150)
    b+='<path d="M400,642C500,628 600,646 700,634S790,636 802,638L802,920L400,920Z" fill="#A9C088"/>'+blades(408,800,lambda x:638,16)
    b+='<path d="M800,638C850,626 900,650 960,632S1080,646 1130,628S1190,630 1204,624L1204,920L800,920Z" fill="#D3B187"/>'+pebble(816,1190,656,700,22,['#BF9A6C','#E3C9A4','#B58F61'])
    b+='<path d="M1202,625C1290,600 1350,560 1420,520S1560,430 1640,400L1640,920L1202,920Z" fill="#B99870"/>'+rock(1330,575,24)+rock(1478,484,30)+pebble(1230,1590,650,700,18,['#A17F57','#CDB089'])
    st=[(200,640),(600,636),(1000,634),(1400,532)]; b+=rail([(60,640),(200,640),(400,640),(600,636),(800,637),(1000,634),(1200,624),(1400,532),(1560,440)])+''.join(stop(*p,start=(i==0)) for i,p in enumerate(st))
    for k,x in enumerate((200,600,1000,1394)): w=cardw(*c[k],fs); b+=card(x-w//2,718,w,*c[k],fs=fs)
    return b,{}
JOBS={'stenosis':(stenosis,['걷다가 자꾸 쉬게 된다면','쉬어 가며 걸으세요']),'sleep':(sleep,['잠이 얕은 밤,','아침부터 바꿔 보세요']),'ankle':(ankle,['삔 발목은 부기가 빠진','다음이 시작입니다'])}
