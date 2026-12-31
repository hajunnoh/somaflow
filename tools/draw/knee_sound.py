"""무릎에서 소리가 나는 세 자리: 관절액 속 빈 공간, 뼈를 넘어가는 힘줄, 무릎뼈와 허벅지뼈가 스치는 면"""
from jobs13 import *
BONE,BONE2,FLUID,CART='#F3E6C8','#CFB88A','#D3E8EE','#9DC4CE'
def marks(x,y,f=1,c=OUT):   # 소리 표시: 짧은 선 셋
    return ''.join(line([(x+f*a,y+b),(x+f*c1,y+d)],c,10) for a,b,c1,d in ((0,-34,30,-54),(8,0,46,0),(0,34,30,54)))
def gap(lab=True,fs=32):   # 두 뼈가 벌어지며 관절액 속에 빈 공간이 생긴다
    o=f'<path d="M104,138C60,190 60,290 104,342L376,342C420,290 420,190 376,138Z" fill="{FLUID}" stroke="#8FB4BF" stroke-width="6"/>'
    o+=f'<path d="M168,-20V44C160,92 92,96 98,150C104,208 176,196 240,196C304,196 376,208 382,150C388,96 320,92 312,44V-20Z" fill="{BONE}" stroke="{BONE2}" stroke-width="6"/><path d="M104,164C118,206 180,196 240,196C300,196 362,206 376,164" fill="none" stroke="{CART}" stroke-width="15" stroke-linecap="round"/>'
    o+=f'<path d="M172,500V440C168,398 98,392 100,336C104,296 180,312 240,312C300,312 376,296 380,336C382,392 312,398 308,440V500Z" fill="{BONE}" stroke="{BONE2}" stroke-width="6"/><path d="M106,326C122,302 184,312 240,312C296,312 358,302 374,326" fill="none" stroke="{CART}" stroke-width="15" stroke-linecap="round"/>'
    o+='<ellipse cx="240" cy="254" rx="76" ry="31" fill="#FFFFFF" stroke="#6F9FAD" stroke-width="6"/><circle cx="146" cy="246" r="11" fill="#FFFFFF" stroke="#6F9FAD" stroke-width="4"/><circle cx="338" cy="264" r="9" fill="#FFFFFF" stroke="#6F9FAD" stroke-width="4"/>'
    o+=marks(424,254)
    return o+(word(240,254+fs*.36,'빈 공간',fs,'#3F6F7D')+word(240,110,'허벅지뼈',fs-3,SOFT)+word(240,420,'정강이뼈',fs-3,SOFT) if lab else '')
def hop(lab=True,fs=32):   # 힘줄이 뼈의 튀어나온 곳을 넘어간다
    o=f'<path d="M-20,372C70,360 116,352 160,286C196,232 284,232 320,286C364,352 410,360 500,372V500H-20Z" fill="{BONE}" stroke="{BONE2}" stroke-width="6"/>'
    ten=lambda x,y,a,op: f'<g opacity="{op}" transform="translate({x} {y}) rotate({a})"><ellipse rx="54" ry="34" fill="#C97B5C" stroke="#9C5439" stroke-width="6"/><path d="M-28,-6H26M-24,9H28" stroke="#E9B59E" stroke-width="6" stroke-linecap="round"/></g>'
    o+=ten(96,300,-38,.38)+ten(384,300,38,1)+f'<path d="M110,214C150,140 318,128 372,206" fill="none" stroke="{OUT}" stroke-width="11" stroke-linecap="round" stroke-dasharray="2 24"/><path d="M352,212L378,216L384,190" fill="none" stroke="{OUT}" stroke-width="11" stroke-linecap="round" stroke-linejoin="round"/>'
    o+=marks(418,238)
    return o+(word(240,430,'튀어나온 뼈',fs-1,SOFT)+word(404,392,'힘줄',fs,'#9C5439') if lab else '')
def rub(lab=True,fs=32): return '<g transform="translate(-26 0)">'+rub0(lab,fs)+'</g>'   # 오른쪽 화살표가 잘리지 않게
def rub0(lab=True,fs=32):   # 무릎뼈와 허벅지뼈가 스친다
    R=random.Random(7)
    o=f'<path d="M-20,56C60,40 168,60 236,140C306,224 300,344 232,412C176,468 60,480 -20,470Z" fill="{BONE}" stroke="{BONE2}" stroke-width="6"/><path d="M196,102C304,186 312,338 214,428" fill="none" stroke="{CART}" stroke-width="17" stroke-linecap="round"/>'
    o+=f'<path d="M352,120C420,132 440,214 428,286C420,340 384,376 350,364C326,354 344,306 340,252C336,196 310,116 352,120Z" fill="{BONE}" stroke="{BONE2}" stroke-width="6"/><path d="M338,344C335,324 343,296 340,252C338,212 328,176 334,144" fill="none" stroke="{CART}" stroke-width="15" stroke-linecap="round"/>'
    o+=''.join(f'<circle cx="{x+R.uniform(-9,9):.0f}" cy="{y}" r="{R.uniform(4,7.5):.1f}" fill="{OUT}"/>' for x,y in ((300,166),(309,186),(314,206),(318,226),(319,246),(319,266),(316,286),(312,306),(306,326)))
    o+=f'<path d="M462,176V322" stroke="{OUT}" stroke-width="11" stroke-linecap="round"/><path d="M446,194L462,174L478,194M446,304L462,324L478,304" fill="none" stroke="{OUT}" stroke-width="11" stroke-linecap="round" stroke-linejoin="round"/>'
    return o+(word(134,276,'허벅지뼈',fs,SOFT)+word(386,98,'무릎뼈',fs,SOFT) if lab else '')
T=[('뚝, 한 번 크게','관절 속 빈 공간'),('툭, 넘어가듯이','뼈를 넘는 힘줄'),('사각사각','무릎뼈가 스치는 면')]
def sound(P):
    W,H,_=lay(P); S=CFG['share']; F=[gap,hop,rub]; b=''
    if P:   # 휴대폰: 그림을 왼쪽에, 글을 오른쪽에 세 줄로
        N=['벌어지는 순간에 나고','같은 각도에서','계단을 오르내릴 때']; N2=['한동안 다시 나지 않아요','되풀이해서 나요','앉았다 일어설 때']
        for i,f in enumerate(F):
            y=20+392*i; b+=lens(24,y,376,lambda f=f:f(True,38),i)
            b+=f'<text x="436" y="{y+94}" font-size="42" font-weight="700" fill="#9A5A1E">{T[i][0]}</text><text x="436" y="{y+162}" font-size="58" font-weight="800" fill="{INK}" letter-spacing="-1">{T[i][1]}</text><text x="436" y="{y+238}" font-size="40" font-weight="500" fill="{SOFT}">{N[i]}</text><text x="436" y="{y+294}" font-size="40" font-weight="500" fill="{SOFT}">{N2[i]}</text>'
        return b,{}
    q,y=(330,330) if S else (486,120)
    for i,f in enumerate(F): cx=280+520*i; w=cardw(*T[i],(29,40)); b+=lens(cx-q/2,y,q,f,i)+card(round(cx-w/2),y+q+(22 if S else 34),w,*T[i],fs=(29,40))
    return b,{}
JOBS={'sound':(sound,['무릎에서 나는 소리,','어디서 날까요'])}
