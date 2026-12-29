#!/usr/bin/env python3
"""글 맨 위 그림에 함께 쓰는 붓: 능선, 나무, 길, 카드"""
import random, math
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
DEFS_=f'''<defs><linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#E9EFE6"/><stop offset=".55" stop-color="#F8F5EA"/><stop offset="1" stop-color="#FBF7EC"/></linearGradient>
<filter id="sh" x="-20%" y="-30%" width="140%" height="170%"><feDropShadow dx="0" dy="6" stdDeviation="9" flood-color="#5A4520" flood-opacity=".18"/></filter></defs>'''
def wrap(W,H,body): return f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="Pretendard Variable, Pretendard">{DEFS}<rect width="{W}" height="{H}" fill="url(#sky)"/>{body}</svg>'
def rail(pts): 
    d=smooth(pts); return f'<path d="{d}" fill="none" stroke="{CREAM}" stroke-width="26" stroke-linecap="round" stroke-linejoin="round"/><path d="{d}" fill="none" stroke="{LINE}" stroke-width="14" stroke-linecap="round" stroke-linejoin="round"/>'

def scatter(fn,x0,x1,yf,n,s0,s1,cols,rnd):
    xs=sorted(rnd.uniform(x0,x1) for _ in range(n)); items=[(yf(x)+rnd.uniform(0,10),x) for x in xs]
    return ''.join(fn(x,y,rnd.uniform(s0,s1),rnd.choice(cols)) for y,x in sorted(items))
SAGE=['#8FAE7E','#7E9F70','#A1BC8C']; PINE=['#54745A','#5F7F62','#668868']; FAR=['#7F9C7B','#8AA784','#76936F']
def tw(t,fs):
    w=0
    for c in t: w+= .875 if '가'<=c<='힣' else .27 if c==' ' else .62 if c.isdigit() else .92 if c in '%mw' else .66 if c=='~' else .32 if c in '.,·:()‘’' else .64
    return w*fs
def cardw(a,b,fs): return round(max(tw(a,fs[0]),tw(b,fs[1]))+56)
def lay(P): return (1000,1200,(37,48)) if P else (1600,900,(29,40))
def put(cx,cy,side,a,b,fs,gap=46):
    """정거장(cx,cy)의 왼쪽·오른쪽·위·아래에 카드를 놓는다"""
    w=cardw(a,b,fs); h=fs[0]*1.28+fs[1]*1.22+36
    x,y={'L':(cx-gap-w,cy-h/2),'R':(cx+gap,cy-h/2),'A':(cx-w/2,cy-gap-h),'B':(cx-w/2,cy+gap)}[side[0]]
    dx,dy=side[1] if len(side)>1 else (0,0)
    return card(round(x+dx),round(y+dy),w,a,b,fs=fs)
def sky(top,mid,low,idn='sky2'): return f'<linearGradient id="{idn}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{top}"/><stop offset=".6" stop-color="{mid}"/><stop offset="1" stop-color="{low}"/></linearGradient>'
def frame(P,body,extra='',bg='url(#sky)',title=None,tc=INK,sc='#8A6D1F',sub='소마플로우 움직임 노트'):
    W,H,_=lay(P); size=f'width="{W}" height="{H}" viewBox="0 0 {W} {H}"'; t=''
    if title:
        size='width="1200" height="630" viewBox="0 30 1600 840"'
        t=''.join(f'<text x="78" y="{148+i*84}" font-size="{62 if max(len(x) for x in title)>11 else 64}" font-weight="800" fill="{tc}" letter-spacing="-1">{l}</text>' for i,l in enumerate(title))
        t+=f'<text x="80" y="{148+len(title)*84-20}" font-size="30" font-weight="600" fill="{sc}">{sub}</text>'
    return f'<svg xmlns="http://www.w3.org/2000/svg" {size} font-family="Pretendard Variable, Pretendard">{DEFS_.replace("</defs>",extra+"</defs>")}<rect y="-10" width="{W}" height="{H+20}" fill="{bg}"/>{body}{t}</svg>'

import numpy as np
CFG={'share':False}
def dense(pts,n=40):
    o=[]
    for i in range(len(pts)-1):
        p0=pts[i-1] if i else pts[0]; p1,p2=pts[i],pts[i+1]; p3=pts[i+2] if i+2<len(pts) else p2
        c1=(p1[0]+(p2[0]-p0[0])/6,p1[1]+(p2[1]-p0[1])/6); c2=(p2[0]-(p3[0]-p1[0])/6,p2[1]-(p3[1]-p1[1])/6)
        for k in range(n):
            t=k/n; u=1-t; o.append((u**3*p1[0]+3*u*u*t*c1[0]+3*u*t*t*c2[0]+t**3*p2[0],u**3*p1[1]+3*u*u*t*c1[1]+3*u*t*t*c2[1]+t**3*p2[1]))
    return o+[pts[-1]]
def place(P,anchors,cards,sides,path,fs,m=26,keep=(),gap=36,stops=None):
    """카드마다 길, 정거장, 다른 카드와 겹치지 않으면서 가장 가까운 자리를 찾는다"""
    W,H,_=lay(P); d=np.array(dense(path)); rects=[]; out=''
    top,bot=(26,H-26) if P else (54,844); fixed=list(keep)+([] if P else [(0,0,860,318)])
    for s,c,sd in zip(anchors,cards,sides):
        w=cardw(*c,fs); h=fs[0]*1.28+fs[1]*1.22+36
        gx,gy=np.meshgrid(np.arange(26,W-26-w,6),np.arange(top,bot-h,6)); x0,y0=gx.ravel(),gy.ravel(); x1,y1=x0+w,y0+h
        bad=((d[None,:,0]>x0[:,None]-m)&(d[None,:,0]<x1[:,None]+m)&(d[None,:,1]>y0[:,None]-m)&(d[None,:,1]<y1[:,None]+m)).any(1)
        for p,q in (stops or anchors): bad|=(p>x0-gap)&(p<x1+gap)&(q>y0-gap)&(q<y1+gap)
        for r in rects+fixed: bad|=(x0<r[2]+16)&(x1>r[0]-16)&(y0<r[3]+16)&(y1>r[1]-16)
        dist=np.hypot(np.maximum(np.maximum(x0-s[0],s[0]-x1),0),np.maximum(np.maximum(y0-s[1],s[1]-y1),0))
        cx,cy=(x0+x1)/2-s[0],(y0+y1)/2-s[1]; v={'A':(0,-1),'B':(0,1),'L':(-1,0),'R':(1,0)}[sd]
        cost=dist+130*(1-(cx*v[0]+cy*v[1])/(np.hypot(cx,cy)+1e-6)); cost[bad]=1e9; j=int(cost.argmin())
        if cost[j]>=1e9: raise SystemExit(f'자리 없음 {c} P={P}')
        rects.append((x0[j],y0[j],x1[j],y1[j])); out+=card(int(x0[j]),int(y0[j]),w,*c,fs=fs)
    return out
def pillc(cx,y,t,fs): w=tw(t,fs)+fs*1.7; return pill(round(cx-w/2),y,round(w),t,fs)
def house(x,y,s,lit='#F6D48A',wall='#E9DDC6',roof='#A9794A'):
    return (f'<rect x="{x-s*.42:.0f}" y="{y-s*.55:.0f}" width="{s*.84:.0f}" height="{s*.55:.0f}" fill="{wall}"/><path d="M{x-s*.56:.0f},{y-s*.52:.0f}L{x},{y-s:.0f}L{x+s*.56:.0f},{y-s*.52:.0f}Z" fill="{roof}"/>'
            f'<rect x="{x-s*.26:.0f}" y="{y-s*.40:.0f}" width="{s*.22:.0f}" height="{s*.20:.0f}" rx="3" fill="{lit}"/><rect x="{x+s*.08:.0f}" y="{y-s*.34:.0f}" width="{s*.18:.0f}" height="{s*.34:.0f}" rx="3" fill="#C9AE86"/>')
def tent(x,y,s): return (f'<path d="M{x-s*.62:.0f},{y}L{x},{y-s*.72:.0f}L{x+s*.62:.0f},{y}Z" fill="#E0B25C"/><path d="M{x-s*.17:.0f},{y}L{x},{y-s*.72:.0f}L{x+s*.20:.0f},{y}Z" fill="#8A5A24"/><path d="M{x-s*.04:.0f},{y}L{x},{y-s*.62:.0f}L{x+s*.12:.0f},{y}Z" fill="#FBE3A6"/>')
def moon(x,y,r,c='#F7EBC4',bg='#3B4E60',idn='mn'): return f'<mask id="{idn}"><rect x="{x-2*r}" y="{y-2*r}" width="{4*r}" height="{4*r}" fill="#fff"/><circle cx="{x+r*.48:.0f}" cy="{y-r*.22:.0f}" r="{r*.86:.0f}" fill="#000"/></mask><circle cx="{x}" cy="{y}" r="{r}" fill="{c}" mask="url(#{idn})"/>'
def stars(pts): return ''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#FFF6D8" opacity=".9"/>' for x,y,r in pts)
