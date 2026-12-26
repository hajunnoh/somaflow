"""글 목록의 '아픈 곳으로 찾기' 그림. 부위 이름은 그림에 넣지 않고 화면에서 링크로 얹는다.
LAB의 자리(%)를 바꾸면 notes/index.html의 --mx, --my(휴대폰), --dx, --dy(PC)도 함께 바꾼다. nav()가 그 HTML을 만든다"""
from jobs8 import *
def backview(x,g,k,look='a'):   # 뒤에서 본 사람. x: 가운데, 높이 단위는 man과 같다
    C=LOOK[look]; T=lambda a,h:f'{x+a*k:.1f},{g-h*k:.1f}'
    L=lambda ps,c,w:f'<path d="M'+'L'.join(T(*q) for q in ps)+f'" fill="none" stroke="{c}" stroke-width="{w*k:.1f}" stroke-linecap="round" stroke-linejoin="round"/>'
    o=''
    for s in (-1,1):
        o+=f'<path d="M{T(s*18,2)}C{T(s*14,34)} {T(s*50,38)} {T(s*56,2)}Z" fill="{C["shoe"]}" stroke="{C["shoe"]}" stroke-width="{8*k:.1f}" stroke-linejoin="round"/>'
        o+=L([(s*35,72),(s*34,30)],SK1,22)+L([(s*30,326),(s*33,190),(s*35,80)],C['leg'],44)
        o+=L([(s*74,484),(s*98,384),(s*104,300)],SK1,20)+f'<circle cx="{x+s*105*k:.1f}" cy="{g-284*k:.1f}" r="{14*k:.1f}" fill="{SK1}"/>'
    o+=L([(0,520),(0,560)],SK1,30)
    o+=f'<path d="M{T(-50,352)}C{T(-62,330)} {T(-54,296)} {T(-34,300)}L{T(34,300)}C{T(54,296)} {T(62,330)} {T(50,352)}Z" fill="{C["leg"]}" stroke="{C["leg"]}" stroke-width="{8*k:.1f}" stroke-linejoin="round"/>'
    for s in (-1,1): o+=L([(s*70,488),(s*88,414)],C['top2'],32)
    o+=f'<path d="M{T(-24,520)}C{T(-52,512)} {T(-80,506)} {T(-82,482)}L{T(-56,440)}C{T(-52,410)} {T(-46,390)} {T(-54,346)}Q{T(0,334)} {T(54,346)}C{T(46,390)} {T(52,410)} {T(56,440)}L{T(82,482)}C{T(80,506)} {T(52,512)} {T(24,520)}Q{T(0,506)} {T(-24,520)}Z" fill="{C["top"]}" stroke="{C["top"]}" stroke-width="{8*k:.1f}" stroke-linejoin="round"/>'
    o+=f'<path d="M{T(0,498)}L{T(0,360)}" stroke="{C["top2"]}" stroke-width="{7*k:.1f}" stroke-dasharray="{1*k:.1f} {15*k:.1f}" stroke-linecap="round" opacity=".9"/><path d="M{T(-20,478)}Q{T(-46,470)} {T(-40,436)}M{T(20,478)}Q{T(46,470)} {T(40,436)}" fill="none" stroke="{C["top2"]}" stroke-width="{5*k:.1f}" stroke-linecap="round" opacity=".55"/>'
    return o+f'<circle cx="{x:.1f}" cy="{g-582*k:.1f}" r="{35*k:.1f}" fill="{C["hair"]}"/><circle cx="{x:.1f}" cy="{g-622*k:.1f}" r="{14*k:.1f}" fill="{C["hair"]}"/><path d="M{T(-31,586)}a{8*k:.1f},{11*k:.1f} 0 0 0 0,{20*k:.1f}M{T(31,586)}a{8*k:.1f},{11*k:.1f} 0 0 1 0,{20*k:.1f}" fill="{SK1}"/>'
# (글, 이름, 몸의 자리(가로, 높이), 휴대폰 이름표 자리, PC 이름표 자리). 자리는 그림 크기에 대한 %
LAB=[('desk-worker-neck-shoulder','목 · 어깨',(-34,508),(17,12),(27,13)),('frozen-shoulder-exercise','오십견',(72,482),(84,15),(71,16)),
     ('back-pain-before-pt','허리 통증',(-22,398),(17,32),(24,33.5)),('herniated-disc-exercise','허리디스크',(2,384),(83,33),(75,35)),
     ('pelvic-tilt-asymmetry','골반',(-40,326),(14,51),(27,54)),('spinal-stenosis-walking','협착증',(16,364),(85,49),(72,52.5)),
     ('knee-discomfort-lower-body','무릎 통증',(-33,190),(17,69.5),(24,73.5)),('osteoporosis-exercise','골다공증',(46,318),(84,65.5),(76,70)),
     ('ankle-sprain-balance','발목 염좌',(-34,46),(18,87.5),(29,90)),('plantar-fasciitis-exercise','족저근막염',(36,6),(82,86),(70,89))]
def scene(P):
    W,H=(1000,1180) if P else (1600,700); x,g,k=(500,1112,1.60) if P else (800,664,.98); R=random.Random(12)
    b=f'<rect width="{W}" height="{H}" fill="#EDF3EA"/>'
    if P: b+=sun(676,74,42)+ridge([(-40,430),(170,330),(380,420),(620,300),(840,400),(1040,340)],W,H,'#D9E4D5')+ridge([(-40,640),(260,570),(560,630),(820,560),(1040,600)],W,H,'#C8D8C0')+''.join(conifer(a,d,s,R.choice(PINE)) for a,d,s in ((44,1010,170),(956,1010,190)))+ridge([(-40,1010),(300,980),(700,992),(1040,970)],W,H,'#AFC79A')
    else: b+=sun(1330,104,46)+ridge([(-40,300),(240,190),(520,290),(860,170),(1180,270),(1420,180),(1640,250)],W,H,'#D9E4D5')+ridge([(-40,440),(360,380),(780,430),(1200,370),(1640,410)],W,H,'#C8D8C0')+''.join(conifer(a,d,s,R.choice(PINE)) for a,d,s in ((60,596,180),(150,604,132),(1540,590,190),(1450,600,140)))+ridge([(-40,602),(420,584),(1000,592),(1640,578)],W,H,'#AFC79A')
    b+=f'<ellipse cx="{x}" cy="{g+3}" rx="{118*k:.0f}" ry="{12*k:.0f}" fill="#7F9670" opacity=".45"/>'+backview(x,g,k,'a')
    for s_,t,(a,h),m,d in LAB:
        px,py=(m if P else d); lx,ly=W*px/100,H*py/100; q=(x+a*k,g-h*k); u=math.hypot(q[0]-lx,q[1]-ly); r=10 if P else 8; e=(q[0]-(q[0]-lx)/u*r*1.5,q[1]-(q[1]-ly)/u*r*1.5)
        b+=f'<path d="M{lx:.0f},{ly:.0f}L{e[0]:.0f},{e[1]:.0f}" stroke="{DK}" stroke-width="{5 if P else 4}" stroke-linecap="round" stroke-dasharray="1 {12 if P else 10}"/><circle cx="{q[0]:.0f}" cy="{q[1]:.0f}" r="{r}" fill="{CREAM}" stroke="{DK}" stroke-width="{5 if P else 4}"/>'
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">{b}</svg>',W,H
def nav():
    li=''.join(f'            <li style="--mx:{m[0]}%;--my:{m[1]}%;--dx:{d[0]}%;--dy:{d[1]}%"><a href="/notes/{s}/">{t}</a></li>\n' for s,t,_,m,d in LAB)
    return ('        <nav class="body-map" aria-label="아픈 곳으로 글 찾기">\n          <picture>\n            <source media="(max-width: 768px)" srcset="/public/images/find-by-body-part-mobile.webp" width="1000" height="1180">\n'
            '            <img src="/public/images/find-by-body-part.webp" srcset="/public/images/find-by-body-part-960.webp 960w, /public/images/find-by-body-part.webp 1600w" sizes="(max-width: 768px) 100vw, 1132px" width="1600" height="700" fetchpriority="high" alt="뒤에서 본 사람의 몸에 목과 어깨, 허리, 골반, 무릎, 발목, 발바닥처럼 자주 아픈 곳을 표시한 그림">\n'
            f'          </picture>\n          <ul>\n{li}          </ul>\n        </nav>\n')
