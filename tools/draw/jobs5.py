"""골다공증: 바람 맞는 나무, 물건 드는 법"""
from jobs4 import *
def gust(x,y,L,w=8,c='#FFFFFF',o=.85,curl=True,f=1):   # 바람 한 줄기
    e=x+L; d=f'M{x},{y}C{x+L*.3:.0f},{y-26*f} {x+L*.55:.0f},{y+20*f} {e-46},{y-4*f}'
    if curl: d+=f'C{e+8},{y-14*f} {e+22},{y-62*f} {e-14},{y-64*f}C{e-40},{y-64*f} {e-44},{y-32*f} {e-20},{y-30*f}'
    return f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" opacity="{o}"/>'
def staked(x,y,h,seed=4):   # 지지대에 묶인 어린 나무: 키만 크고 줄기가 가늘다
    r=random.Random(seed); o=''
    for sx in (-1,1): o+=f'<path d="M{x+sx*h*.115:.0f},{y+6}L{x+sx*h*.105:.0f},{y-h*.50:.0f}" stroke="#C39A66" stroke-width="{h*.024:.0f}" stroke-linecap="round"/>'
    o+=f'<path d="M{x},{y}L{x},{y-h*.90:.0f}" stroke="#7D6A58" stroke-width="{h*.017:.1f}" stroke-linecap="round"/>'
    for t in (.44,.30): o+=f'<path d="M{x-h*.107:.0f},{y-h*t:.0f}Q{x},{y-h*(t-.018):.0f} {x+h*.107:.0f},{y-h*t:.0f}" stroke="#A8552F" stroke-width="{h*.013:.0f}" fill="none" stroke-linecap="round"/>'
    for sx,t,l in ((-1,.60,.10),(1,.66,.11),(-1,.74,.09),(1,.80,.08)): o+=f'<path d="M{x},{y-h*t:.0f}L{x+sx*h*l:.0f},{y-h*(t+.07):.0f}" stroke="#7D6A58" stroke-width="{h*.010:.0f}" stroke-linecap="round"/>'
    for cx,cy,q in ((0,.95,.062),(-.055,.90,.055),(.055,.89,.055),(-.09,.82,.052),(.085,.80,.055),(0,.83,.06),(-.10,.69,.045),(.11,.74,.046),(.02,.74,.04)): o+=f'<circle cx="{x+cx*h:.0f}" cy="{y-cy*h:.0f}" r="{q*h:.0f}" fill="{r.choice(["#9DBB86","#A9C48F","#8FAE7E"])}" opacity=".95"/>'
    return o
def sturdy(x,y,s,seed=11,lean=-.10):   # 바람을 맞고 자란 나무: 줄기가 굵다
    r=random.Random(seed); o=[]; tips=[]
    def br(x0,y0,a,l,w,d):
        x1,y1=x0+math.cos(a)*l,y0-math.sin(a)*l; o.append(f'<line x1="{x0:.1f}" y1="{y0:.1f}" x2="{x1:.1f}" y2="{y1:.1f}" stroke="#7D6A58" stroke-width="{w:.1f}" stroke-linecap="round"/>')
        if d<3: tips.append((x1,y1))
        if d==0: return
        for da in (r.uniform(.34,.52),-r.uniform(.40,.62)): br(x1,y1,a+da-.03,l*r.uniform(.70,.80),w*.60,d-1)
    top=(x-math.sin(lean)*s*.26,y-math.cos(lean)*s*.26); w0,w1=s*.075,s*.056
    o.append(f'<path d="M{x-w0*1.9:.0f},{y+8}Q{x-w0*.95:.0f},{y-s*.03:.0f} {x-w0*.72:.0f},{y-s*.10:.0f}L{top[0]-w1:.0f},{top[1]:.0f}L{top[0]+w1:.0f},{top[1]:.0f}L{x+w0*.80:.0f},{y-s*.10:.0f}Q{x+w0*1.0:.0f},{y-s*.03:.0f} {x+w0*2.0:.0f},{y+8}Z" fill="#7D6A58"/>')
    o.append(f'<circle cx="{top[0]:.0f}" cy="{top[1]:.0f}" r="{w1*1.02:.0f}" fill="#7D6A58"/>')
    for da in (.46,-.52): br(top[0]-w1*.3*(1 if da>0 else -1),top[1]+w1*.2,math.pi/2+lean+da,s*.21,s*.072,4)
    cols=['#7E9F70','#8FAE7E','#6F9164','#9DBB86']
    return ''.join(o)+''.join(f'<circle cx="{a+r.uniform(-6,10):.1f}" cy="{c+r.uniform(-6,6):.1f}" r="{s*r.uniform(.05,.074):.1f}" fill="{r.choice(cols)}" opacity=".94"/>' for a,c in tips)
def flying(pts): return ''.join(f'<ellipse cx="{x}" cy="{y}" rx="13" ry="7" fill="{c}" transform="rotate({a} {x} {y})"/>' for x,y,a,c in pts)
def bones(P):   # 골다공증: 묶어 둔 나무와 바람을 맞은 나무
    W,H,fs=lay(P); S=CFG['share']; c=[('묶어 둔 나무','줄기가 가늘다'),('바람을 맞은 나무','줄기가 굵다')]; L=['#8FAE7E','#C9B45E','#7E9F70']
    if P:
        b=ridge([(-40,520),(200,450),(420,490),(700,420),(1040,480)],W,H,'#D3DED0')+ridge([(-40,640),(300,600),(700,636),(1040,590)],W,H,'#C2D2B8')+ridge([(-40,930),(300,906),(700,930),(1040,900)],W,H,'#A9C08F')
        b+=''.join(gust(*g) for g in ((330,150,330),(560,250,220)))+staked(178,944,760)+sturdy(622,950,560)
        b+=flying([(905,330,-24,L[0]),(930,250,18,L[1]),(955,480,-14,L[2]),(820,190,30,L[1])])
        x=[196,682]; y=1000
    else:
        b=ridge([(-40,480),(300,420),(620,450),(960,350),(1300,400),(1640,320)],W,H,'#D3DED0')+ridge([(-40,570),(400,530),(900,560),(1640,510)],W,H,'#C2D2B8')+ridge([(-40,690),(400,664),(900,690),(1640,660)],W,H,'#A9C08F')
        if S: a,z,h,q=1010,1320,600,430; g=((120,420,330),(330,520,260),(90,600,240)); f=[(1540,300,-24,L[0]),(1556,420,18,L[1]),(1530,520,-14,L[2])]
        else: a,z,h,q=400,1090,630,560; g=((560,180,330),(650,320,230),(560,470,230)); f=[(1400,200,-24,L[0]),(1450,320,18,L[1]),(1390,470,-14,L[2]),(1500,180,30,L[1])]
        b+=''.join(gust(*t) for t in g)+staked(a,694,h)+sturdy(z,698,q)+flying(f); x=[a,z]; y=728
    for i in (0,1): w=cardw(*c[i],fs); b+=card(round(min(max(x[i]-w/2,34),W-34-w)),y,w,*c[i],fs=fs)
    return b,{}
SKIN='#E2B892'; HAIR='#5E5148'; TOP='#7E9F70'; LEG='#6B6259'; SHOE='#A8552F'
def pot(x,y,s):   # 화분
    return (f'<path d="M{x-s*.42:.0f},{y-s*.62:.0f}L{x+s*.42:.0f},{y-s*.62:.0f}L{x+s*.30:.0f},{y}L{x-s*.30:.0f},{y}Z" fill="#C4804F"/><rect x="{x-s*.48:.0f}" y="{y-s*.74:.0f}" width="{s*.96:.0f}" height="{s*.18:.0f}" rx="{s*.04:.0f}" fill="#D29262"/>'
        +''.join(f'<path d="M{x},{y-s*.72:.0f}Q{x+a*s*.5:.0f},{y-s*1.0:.0f} {x+a*s:.0f},{y-s*(1.42-abs(a)*.5):.0f}Q{x+a*s*.2:.0f},{y-s*1.18:.0f} {x},{y-s*.72:.0f}Z" fill="{c}"/>' for a,c in ((-.42,'#7E9F70'),(.42,'#7E9F70'),(-.20,'#8FAE7E'),(.20,'#6F9164'),(0.02,'#9DBB86'))))
def person(x,y,k,good):   # 옆에서 본 사람. (x,y)는 발목, 오른쪽을 본다. 몸통 1, 허벅지와 종아리 .85, 팔 1.45의 비율
    q=lambda a,b:(x+a*k,y+b*k); T=lambda p:f'{p[0]:.0f},{p[1]:.0f}'
    def limb(d,c,w): return f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w*k:.0f}" stroke-linecap="round" stroke-linejoin="round"/>'
    if good: kn,hp,sh,hd,ha,c1,c2,tilt=q(30,-145),q(-86,-232),q(62,-326),q(124,-374),q(112,-72),q(-30,-272),q(20,-304),-8
    else: kn,hp,sh,hd,ha,c1,c2,tilt=q(-4,-147),q(-30,-291),q(96,-306),q(158,-268),q(140,-72),q(-34,-374),q(62,-396),72
    o=limb(f'M{T(q(-12,14))}L{T(q(44,14))}',SHOE,26)+limb(f'M{T(q(0,0))}L{T(kn)}L{T(hp)}',LEG,40)
    o+=limb(f'M{T(sh)}L{T((sh[0]*.4+hd[0]*.6,sh[1]*.4+hd[1]*.6))}',SKIN,24)+limb(f'M{T(hp)}C{T(c1)} {T(c2)} {T(sh)}',TOP,58)
    e=(hp[0]+(c1[0]-hp[0])*.16,hp[1]+(c1[1]-hp[1])*.16); o+=limb(f'M{T(hp)}L{T(e)}',LEG,59)
    hx,hy=hd; o+=f'<g transform="rotate({tilt} {hx:.0f} {hy:.0f})"><circle cx="{hx-40*k:.0f}" cy="{hy-12*k:.0f}" r="{13*k:.0f}" fill="{HAIR}"/><circle cx="{hx-4*k:.0f}" cy="{hy-4*k:.0f}" r="{35*k:.0f}" fill="{HAIR}"/><circle cx="{hx+7*k:.0f}" cy="{hy+6*k:.0f}" r="{29*k:.0f}" fill="{SKIN}"/></g>'
    el=((sh[0]+ha[0])/2+(-6 if good else -4)*k,(sh[1]+ha[1])/2); wr=(el[0]*.18+ha[0]*.82,el[1]*.18+ha[1]*.82)
    arm=limb(f'M{T(wr)}L{T(ha)}',SKIN,21)+limb(f'M{T(sh)}L{T(el)}L{T(wr)}','#6A8C5F',27)
    return o,arm,hp,sh
def lift(P):   # 화분을 들 때: 등을 말기와 엉덩이 접기
    W,H,fs=lay(P); c=[('등을 둥글게 말면','척추뼈 앞쪽이 눌립니다'),('엉덩이를 뒤로 접으면','무게를 다리가 나눠 듭니다')]; b=''
    pan=[('#F3E3D6','#E6CDBB'),('#E6EFDC','#C6D8B2')]
    for i,(bg,g) in enumerate(pan):
        if P: x0,y0,w,h=0,i*600,1000,601; X,k=170,1.17; Y=y0+526; gy=y0+552
        else: x0,y0,w,h=i*800,-10,801,920; X,Y,k=x0+350,628,1.48; gy=656
        b+=f'<rect x="{x0}" y="{y0}" width="{w}" height="{h}" fill="{bg}"/><rect x="{x0}" y="{gy}" width="{w}" height="{y0+h-gy}" fill="{g}"/>'
        body,arm,hp,sh=person(X,Y,k,i==1); px=X+(140 if i==0 else 114)*k
        b+=body+pot(px,Y+26*k,122*k)+arm
        if i==1: b+=f'<path d="M{hp[0]-30*k:.0f},{hp[1]-44*k:.0f}L{sh[0]-34*k:.0f},{sh[1]-46*k:.0f}" stroke="{LINE}" stroke-width="{7*k:.0f}" stroke-linecap="round" stroke-dasharray="{1*k:.0f} {17*k:.0f}"/>'
        else: b+=f'<path d="M{hp[0]-48*k:.0f},{hp[1]-6*k:.0f}C{X-78*k:.0f},{Y-428*k:.0f} {X+78*k:.0f},{Y-462*k:.0f} {sh[0]+36*k:.0f},{sh[1]-38*k:.0f}" fill="none" stroke="#B4553A" stroke-width="{7*k:.0f}" stroke-linecap="round" stroke-dasharray="{1*k:.0f} {17*k:.0f}"/>'
        w1=cardw(*c[i],fs); b+=card(1000-34-w1,y0+60 if i==0 else y0+250,w1,*c[i],fs=fs) if P else card(x0+400-w1//2,728,w1,*c[i],fs=fs)
    return b,{}
JOBS={'bones':(bones,['골다공증 운동,','뼈에도 무게가 필요합니다']),'lift':(lift,['등은 길게,','엉덩이는 뒤로'])}
