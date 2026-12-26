"""글마다 하나씩: 글에 적힌 내용만 그림으로 옮긴다"""
import sys, random, math
from art import *
G2=(('#D3DDCF',),)
def stones(pts,rx,ry):   # 징검다리 돌
    return ''.join(f'<ellipse cx="{x}" cy="{y+ry*.55:.0f}" rx="{rx}" ry="{ry}" fill="#8FA9A6" opacity=".55"/><ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="#D9D2C3"/><ellipse cx="{x-rx*.12:.0f}" cy="{y-ry*.22:.0f}" rx="{rx*.74:.0f}" ry="{ry*.6:.0f}" fill="#EFE9DC"/>' for x,y in pts)
def bench(x,y,s): return (f'<g fill="#A9794A"><rect x="{x-s*.5:.0f}" y="{y-s*.62:.0f}" width="{s}" height="{s*.11:.0f}" rx="4"/><rect x="{x-s*.5:.0f}" y="{y-s*.46:.0f}" width="{s}" height="{s*.11:.0f}" rx="4"/><rect x="{x-s*.56:.0f}" y="{y-s*.27:.0f}" width="{s*1.12:.0f}" height="{s*.12:.0f}" rx="4"/></g>'
    f'<g fill="#7A6450"><rect x="{x-s*.42:.0f}" y="{y-s*.64:.0f}" width="{s*.07:.0f}" height="{s*.64:.0f}"/><rect x="{x+s*.35:.0f}" y="{y-s*.64:.0f}" width="{s*.07:.0f}" height="{s*.64:.0f}"/></g>')
def hills(P,r,peaks=True,sun=True):
    W,H,_=lay(P); b=''
    if P:
        if sun: b+='<circle cx="815" cy="120" r="58" fill="#F2DDA0" opacity=".9"/>'
        b+=ridge([(-40,330),(90,270),(200,180),(270,140),(350,196),(430,150),(520,230),(680,300),(860,282),(1040,330)],W,H,'#C3D0C0')
        b+=ridge([(-40,420),(200,372),(430,356),(640,400),(840,372),(1040,392)],W,H,'#AFC2A8')
        b+=ridge([(-40,600),(200,560),(460,540),(700,500),(880,520),(1040,540)],W,H,'#93AD8C')
        b+=ridge([(-40,790),(240,740),(480,760),(740,720),(1040,740)],W,H,'#A9BF93')
        b+=ridge([(-40,960),(260,940),(560,960),(1040,930)],W,H,'#BDCDA2')
    else:
        if sun: b+='<circle cx="1180" cy="150" r="62" fill="#F2DDA0" opacity=".9"/>'
        b+=ridge([(-40,470),(300,430),(620,400),(860,330),(1010,250),(1090,205),(1150,235),(1210,150),(1262,118),(1310,165),(1370,110),(1425,92),(1480,150),(1560,215),(1640,240)],W,H,'#C3D0C0')
        b+=ridge([(-40,560),(260,520),(560,500),(800,430),(1000,372),(1180,330),(1330,290),(1470,280),(1640,300)],W,H,'#AFC2A8')
        b+=ridge([(-40,640),(300,610),(620,590),(860,520),(1010,455),(1130,430),(1290,470),(1450,520),(1640,540)],W,H,'#93AD8C')
        b+=ridge([(-40,730),(420,700),(700,640),(960,600),(1200,640),(1640,640)],W,H,'#A9BF93')
        b+=ridge([(-40,800),(300,780),(700,770),(1100,790),(1640,760)],W,H,'#BDCDA2')
    return b
PS=[(240,1030),(720,810),(285,575),(705,330)]; LS=[(210,770),(610,655),(1010,505),(1390,318)]
PR=[(240,1030),(480,975),(720,810),(520,690),(285,575),(480,480),(705,330)]; LR=[(210,770),(400,722),(610,655),(810,590),(1010,505),(1200,420),(1390,318)]

def shoulder(P):   # 오십견: 같은 나무의 세 계절
    W,H,fs=lay(P); b=''
    cards=[('약 3개월까지 · 아픈 시기','달래기'),('약 3~12개월 · 굳는 시기','넓히기'),('약 12~18개월 이상 · 풀리는 시기','기르기')]
    cols=[('#D9E0E2','#C5CFD0','#E9EDEC'),('#E3E8DA','#C9D5B9','#D6DFC4'),('#E4EFD9','#A9C592','#BCD2A4')]
    def tree(x,y,s,k):
        r=random.Random(5); o=[]; tips=[]
        def br(x0,y0,a,l,w,d):
            x1,y1=x0+math.cos(a)*l,y0-math.sin(a)*l; o.append(f'<line x1="{x0:.1f}" y1="{y0:.1f}" x2="{x1:.1f}" y2="{y1:.1f}" stroke="#7D6A58" stroke-width="{w:.1f}" stroke-linecap="round"/>')
            if d==0: tips.append((x1,y1)); return
            if d<3: tips.append((x1,y1))
            for da in (r.uniform(.32,.55),-r.uniform(.32,.55)): br(x1,y1,a+da,l*r.uniform(.70,.80),w*.66,d-1)
        br(x,y,math.pi/2,s*.30,s*.055,5)
        if k==1: o+=[f'<circle cx="{a:.1f}" cy="{c:.1f}" r="{s*.017:.1f}" fill="{r.choice(["#9DBB7C","#B7CC8C","#C9D79C"])}"/>' for a,c in tips]
        if k==2: o=o+[f'<circle cx="{a+r.uniform(-6,6):.1f}" cy="{c+r.uniform(-6,6):.1f}" r="{s*r.uniform(.05,.075):.1f}" fill="{r.choice(["#7E9F70","#8FAE7E","#6F9164","#9DBB86"])}" opacity=".93"/>' for a,c in tips]
        return ''.join(o)
    for k,(bg,g1,g2) in enumerate(cols):
        if P:
            y0=k*400; b+=f'<rect x="0" y="{y0}" width="{W}" height="401" fill="{bg}"/>'
            b+=f'<clipPath id="r{k}"><rect x="0" y="{y0}" width="{W}" height="400"/></clipPath><g clip-path="url(#r{k})">'+ridge([(-40,y0+300),(260,y0+276),(620,y0+300),(1040,y0+262)],W,y0+420,g1)+ridge([(-40,y0+352),(300,y0+338),(700,y0+356),(1040,y0+330)],W,y0+420,g2)+'</g>'
            b+=tree(205,y0+352,268,k)+card(384,y0+128,cardw(*cards[k],fs),*cards[k],fs=fs)
        else:
            x0=k*534; b+=f'<clipPath id="r{k}"><rect x="{x0}" y="-10" width="535" height="920"/></clipPath><g clip-path="url(#r{k})"><rect x="{x0}" y="-10" width="535" height="920" fill="{bg}"/>'+ridge([(-40,600),(300,560),(700,590),(1000,556),(1300,580),(1640,550)],W,H,g1)+ridge([(-40,690),(400,664),(800,690),(1200,664),(1640,680)],W,H,g2)+'</g>'
            b+=tree([267,800,1334][k],704,384,k)
            w=cardw(*cards[k],fs); b+=card([267,800,1334][k]-w//2,730,w,*cards[k],fs=fs)
    return b,{}

def steps4(P,cards,sides_p,sides_l,deco=None,seed=3,m=26):
    W,H,fs=lay(P); r=random.Random(seed); st=PS if P else LS
    b=hills(P,r)
    if P:
        b+=scatter(conifer,20,250,lambda x:402,8,70,104,FAR,r)+scatter(conifer,790,985,lambda x:560,8,92,128,PINE,r)+scatter(round_,30,215,lambda x:800,5,96,124,SAGE,r)+scatter(round_,800,985,lambda x:1010,5,108,136,SAGE,r)
    else:
        b+=scatter(conifer,1440,1600,lambda x:330,6,56,84,FAR,r)+scatter(conifer,1120,1330,lambda x:520,11,74,108,PINE,r)+scatter(round_,760,960,lambda x:680,6,66,90,SAGE,r)+scatter(round_,330,520,lambda x:808,5,66,86,SAGE,r)+scatter(round_,1180,1580,lambda x:812,9,70,96,SAGE,r)
    if deco: b+=deco(P)
    b+=rail(PR if P else LR)+''.join(stop(*p,start=(i==0)) for i,p in enumerate(st))
    b+=place(P,st,cards,sides_p if P else sides_l,PR if P else LR,fs,m=m)
    return b,{}
SP='BLRL'; SL='ABAB'
