"""Các cảnh của tập. Chạy: python <skill>/scripts/build.py <thư mục dự án>"""
from kit import *
phim=Phim(__file__.replace('\\','/').rsplit('/',1)[0],'Bảy đồng xu')

# 1 đếm xu
@phim.canh('dem',tu='L01')
def dem(c):
    s=c.id
    svg=defs(s)+f'<g id="{s}-c">'+planks(s)+glow(s,960,330,1150)+''.join(coin(f'{s}-x{i}',420+i*216,560,84) for i in range(6))+'</g>'+vg(s)
    js=f'''const C={c.ev('count')};R.scene("{s}",D,t=>{{R.cam("{s}-c",1+.012*t);R.set("{s}-g",{{opacity:R.flick(t)}});let n=0;C.forEach((c,i)=>{{const k=R.cl((t-c+.12)/.12);if(t>=c)n=i+1;R.set("{s}-x"+i,{{opacity:t<c-.12?0:1,transform:`translate(${{420+i*216}} ${{560-(1-k*k)*420}}) rotate(${{(1-k)*120+i*23}})`}})}});R.$("{s}-n").textContent=n||"";R.$("{s}-n").style.opacity=n?1:0;R.card("{s}-k",t,{c.f("L01",.3):.2f})}});'''
    return svg,f'<div id="{s}-n" class="so" style="left:0;width:1920px;top:150px;text-align:center"></div><div id="{s}-k" class="card" style="left:680px;top:716px">Đếm xu, đừng đếm người</div>',js

# 2 sáu người
@phim.canh('sau6',tu='L02')
def sau6(c):
    s=c.id;ks=['che','vo','chong','linh','thay','co'];xs=[-250,-130,-20,95,205,310]
    svg=defs(s)+f'<g id="{s}-c">'+river(s)+glow(s,1370,560,620)+f'<g id="{s}-b">'+lantern(1340,770,1.05)+person(s+'t','tin',470,800,1.15,legs=False,arms=('M-46,-150 Q-30,-110 10,-116','M46,-150 Q56,-118 24,-104'))+f'<path d="M500,560 L330,1010" stroke="{K}" stroke-width="22" stroke-linecap="round"/><path d="M500,560 L330,1010" stroke="#8A623C" stroke-width="12" stroke-linecap="round"/>'+''.join(person(f'{s}p{i}',k,930+xs[i]*1.12,812,.9,legs=False) for i,k in enumerate(ks))+f'<g transform="translate(930 860) scale(1.12)">{boat(s)}</g></g>'+fogs(s)+'</g>'+vg(s)
    cnt=[c.f('L02')+.5+i*.2 for i in range(6)]
    js=f'''const C={json.dumps(cnt)};R.scene("{s}",D,t=>{{R.cam("{s}-c",1.02+.012*t,900,650);R.waves("{s}",t,6,620,62);R.fog("{s}",t);R.set("{s}-g",{{opacity:R.flick(t)}});R.set("{s}-b",{{transform:`translate(${{t*7}} ${{Math.sin(t*1.5)*6}}) rotate(${{Math.sin(t*1.2)*.7}} 930 860)`}});R.face("{s}t",t,{{look:1,seed:1}});for(let i=0;i<6;i++){{R.face("{s}p"+i,t,{{seed:i+2,look:i%2?-.6:.5}});R.pop("{s}-n"+i,t,C[i])}}}});'''
    return svg,''.join(f'<div id="{s}-n{i}" class="so" style="font-size:88px;left:{880+xs[i]*1.12:.0f}px;width:100px;top:400px;text-align:center">{i+1}</div>' for i in range(6)),js

# 3 đồng thứ bảy: nhìn thẳng xuống miệng lon
@phim.canh('bay7',tu='L03')
def bay7(c):
    s=c.id;pos=[(-150,-90),(20,-150),(165,-70),(-120,95),(40,40),(170,110)]
    svg=defs(s)+f'<g id="{s}-c">'+planks(s)+f'<circle cx="730" cy="530" r="420" fill="#000" opacity=".35"/><circle cx="720" cy="510" r="400" fill="#7F8782" {ST}/><circle cx="720" cy="510" r="368" fill="#2B211A" {ST}/><circle cx="720" cy="510" r="330" fill="#1A120D"/>'+''.join(coin(f'{s}-x{i}',720+x,510+y,88) for i,(x,y) in enumerate(pos))+coin(s+'-o',690,560,96,True)+f'<circle id="{s}-r" cx="690" cy="560" r="130" fill="none" stroke="#E8503A" stroke-width="10" opacity="0"/>'+glow(s,900,300,1100)+'</g>'+f'<rect id="{s}-red" width="1920" height="1080" fill="#7A1009" opacity="0"/>'+vg(s)
    moc=c.ev('seventh')
    js=f'''const c={moc:.3f};R.scene("{s}",D,t=>{{const k=R.cl((t-c+.16)/.16),z=R.e(t,c,.5),sh=t>c?Math.sin((t-c)*70)*9*Math.exp(-(t-c)*9):0;R.cam("{s}-c",1+.01*t+.07*z,700,540,sh,0);R.set("{s}-g",{{opacity:R.flick(t)*(1-.45*z)}});R.set("{s}-o",{{opacity:t<c-.16?0:1,transform:`translate(690 ${{560-(1-k*k)*620}}) rotate(${{(1-k)*200+12}}) scale(${{1+.5*(1-k)}})`}});R.set("{s}-r",{{opacity:R.e(t,c+.25,.25)}});R.set("{s}-red",{{opacity:.24*z}});R.$("{s}-n6").style.opacity=t<c?R.e(t,.1,.2):0;R.pop("{s}-n7",t,c)}});'''
    return svg,f'<div id="{s}-n6" class="so" style="font-size:420px;left:1240px;width:460px;top:290px;text-align:center">6</div><div id="{s}-n7" class="so sodo" style="font-size:480px;left:1240px;width:460px;top:260px;text-align:center">7</div>',js

# 4 ông Sáu dặn
@phim.canh('dan',tu='L04')
def dan(c):
    s=c.id
    svg=defs(s)+bg(s)+glow(s,1500,220,760)+bust(s+'p','sau',600,470,3,s)+vg(s)
    js=f'''const k={c.talk('L05')};R.scene("{s}",D,t=>{{R.set("{s}-g",{{opacity:R.flick(t)*.75}});R.face("{s}p",t,{{talk:k,look:.7,brow:12}});R.card("{s}-1",t,{c.f('L05',.12):.2f});R.card("{s}-2",t,{c.f('L05',.48):.2f});R.card("{s}-3",t,{c.f('L05',.68):.2f})}});'''
    return svg,f'<div class="card xanh" id="{s}-1" style="left:1030px;top:270px">Dư: để trên ván mũi</div><div class="card do" id="{s}-2" style="left:1030px;top:390px">Đừng bỏ túi</div><div class="card do" id="{s}-3" style="left:1030px;top:510px">Đừng liệng xuống sông</div>',js

# 5 trả ba lần
@phim.canh('tra',tu='L06')
def tra(c):
    s=c.id;bk,fr=tin(s,760,650,1.35);tk=c.ev('take')
    svg=defs(s)+f'<g id="{s}-c">'+planks(s)+glow(s,1150,260,1100)+bk+coin(s+'-o',760,430,84,True)+fr+hand(s+'-h',NV['tin']['ao'],'#E2B384')+'</g>'+f'<rect id="{s}-red" width="1920" height="1080" fill="#7A1009" opacity="0"/>'+vg(s)
    js=f'''const K={tk:.3f},B={c.ev('back')};R.scene("{s}",D,t=>{{const go=R.e(t,K-.75,.6),out=R.e(t,K+.1,.8);let x=1500-540*go+900*out,y=330+30*go-90*out,cx=760,cy=700,op=0,rot=0;R.set("{s}-h",{{transform:`translate(${{x+(1-go)*900}} ${{y}}) rotate(-4)`}});if(t>=K&&t<K+1.2){{cx=x-22;cy=y+4;op=1}}let n=0;B.forEach((b,i)=>{{if(t>=b)n=i+1;const f=.3;if(t>=b-f&&t<b+.05){{const k=(t-b+f)/f;op=1;cx=760+(1-k)*(i%2?-430:430);cy=440-(1-k)*330-Math.sin(k*Math.PI)*90;rot=k*420}}}});R.set("{s}-o",{{opacity:op,transform:`translate(${{cx}} ${{cy}}) rotate(${{rot}})`}});const L=B.reduce((m,b)=>t>=b?b:m,-9),sh=Math.sin((t-L)*60)*7*Math.exp(-(t-L)*9),z=R.e(t,B[2],.6);R.cam("{s}-c",1+.012*t+.06*z,800,560,L>0?sh:0,0);R.set("{s}-g",{{opacity:R.flick(t)*(1-.4*z)}});R.set("{s}-red",{{opacity:.22*z}});R.$("{s}-n").textContent=n||"";R.pop("{s}-n",t,L>0?L:99);R.$("{s}-n").style.color=n>2?"#E8503A":"#F2C765";R.pop("{s}-k",t,B[2]+.12)}});'''
    return svg,f'<div id="{s}-n" class="so" style="font-size:380px;left:1240px;width:460px;top:200px;text-align:center"></div><div id="{s}-k" class="so sodo" style="font-size:130px;left:1140px;width:660px;top:600px;text-align:center">BA LẦN</div>',js

# 6 tựa
@phim.canh('tua',tu='L09')
def tua(c):
    s=c.id
    svg=f'<defs>{rg(s+"-r",(0,"#17323A",1),(1,"#060A0D",1),r=.7)}</defs><rect width="1920" height="1080" fill="url(#{s}-r)"/>'+''.join(f'<path id="{s}-w{i}" fill="none" stroke="#5E8C95" stroke-width="3" opacity=".22"/>' for i in range(5))+''.join(coin(f'{s}-x{i}',960+(i-3)*150,700,50,i==6) for i in range(7))
    js=f'''R.scene("{s}",D,t=>{{const o=1-R.e(t,D-.4,.35);R.waves("{s}",t,5,800,54);for(let i=0;i<7;i++){{const k=R.e(t,.35+i*.13,.3);R.set("{s}-x"+i,{{opacity:k*o,transform:`translate(${{960+(i-3)*150}} ${{690+Math.sin(t*1.6+i*.8)*8+(1-k)*-40}})`}})}}R.$("{s}-1").style.opacity=R.e(t,.05,.5)*o;R.$("{s}-2").style.opacity=R.e(t,.2,.5)*o;}});'''
    return svg,f'<div id="{s}-1" style="position:absolute;left:0;width:1920px;top:226px;text-align:center;font:700 44px The;color:#E8705A;letter-spacing:8px">CHUYỆN MA SÔNG NƯỚC</div><div id="{s}-2" style="position:absolute;left:0;width:1920px;top:320px;text-align:center;font:700 190px/1.2 So;color:#F3E8CF">BẢY ĐỒNG XU</div>',js

# 7 bến chiều
@phim.canh('ben',tu='L11')
def ben(c):
    s=c.id
    dock='<path d="M-200,850 H900 L860,900 H-200Z" fill="#6B4A2F" '+ST+'/>'+''.join(f'<path d="M{x},890 V1120" stroke="{K}" stroke-width="34"/><path d="M{x},890 V1120" stroke="#4A301D" stroke-width="22"/>' for x in(90,420,760))+''.join(f'<path d="M{x},852 l-18,46" stroke="#3A2415" stroke-width="5"/>' for x in range(0,880,110))
    svg=defs(s)+f'<g id="{s}-c">'+river(s,True)+f'<g id="{s}-b"><g transform="translate(1330 900) scale(.82)">{lantern(420,-60,.9)}{boat(s)}</g></g>'+dock+person(s+'t','tin',330,858,1.3)+person(s+'o','sau',650,858,1.25,sid=s)+'</g>'+vg(s)
    js=f'''const k={c.talk('L11')};R.scene("{s}",D,t=>{{R.cam("{s}-c",1+.014*t,620,700);R.waves("{s}",t,6,620,62);R.set("{s}-b",{{transform:`translate(0 ${{Math.sin(t*1.4)*7}}) rotate(${{Math.sin(t*1.1)*.8}} 1330 900)`}});R.face("{s}t",t,{{talk:k,seed:1}});R.face("{s}o",t,{{look:.8,seed:3}});R.card("{s}-1",t,{c.f('L11',.12):.2f});R.card("{s}-2",t,{c.f('L11',.74):.2f})}});'''
    return svg,f'<div class="card" id="{s}-1" style="left:150px;top:236px">Tín, 22 tuổi</div><div class="card" id="{s}-2" style="left:540px;top:236px">Ông Sáu Lành</div>',js

# 8 sông đêm một chiếc đò
@phim.canh('dem1',tu='L12')
def dem1(c):
    s=c.id
    svg=defs(s)+f'<g id="{s}-c">'+river(s,hor=470)+f'<g id="{s}-b">'+glow(s,1075,600,360)+f'<ellipse cx="1060" cy="770" rx="60" ry="120" fill="#F0A544" opacity=".13"/><g transform="translate(960 700) scale(.42)">{lantern(230,-60,1.1)}{person(s+"o","sau",-420,-10,1.2,legs=False,sid=s)}<path d="M-390,-190 L-560,130" stroke="#8A623C" stroke-width="14" stroke-linecap="round"/>{boat(s)}</g></g>'+fogs(s)+'</g>'+vg(s)
    js=f'''R.scene("{s}",D,t=>{{R.cam("{s}-c",1.16-.02*t,960,640);R.waves("{s}",t,6,540,74,10);R.fog("{s}",t);R.set("{s}-g",{{opacity:R.flick(t)}});R.face("{s}o",t,{{look:1}});R.set("{s}-b",{{transform:`translate(${{-90+t*30}} ${{Math.sin(t*1.5)*5}})`}});R.card("{s}-1",t,{c.f('L12',.05):.2f});R.card("{s}-2",t,{c.f('L12',.66):.2f})}});'''
    return svg,f'<div class="card" id="{s}-1" style="left:130px;top:110px">Bến Cây Gáo</div><div class="card vang" id="{s}-2" style="left:130px;top:220px">Ban đêm: một chiếc đò</div>',js

# 9 ông Sáu chèo
@phim.canh('cheo',tu='L13')
def cheo(c):
    s=c.id
    svg=defs(s)+f'<g id="{s}-c">'+river(s,hor=500)+glow(s,1330,430,760)+f'<g id="{s}-b">{lantern(1290,900,1.6)}<g id="{s}-oar"><path d="M900,430 L420,1130" stroke="{K}" stroke-width="34" stroke-linecap="round"/><path d="M900,430 L420,1130" stroke="#8A623C" stroke-width="21" stroke-linecap="round"/></g>'+person(s+'o','sau',760,1010,2.1,legs=False,sid=s,arms=('M-40,-150 Q-34,-106 22,-122','M44,-150 Q66,-122 36,-138'))+f'<g transform="translate(1000 1060) scale(1.75)">{boat(s,False)}</g></g>'+fogs(s)+'</g>'+vg(s)
    js=f'''R.scene("{s}",D,t=>{{R.cam("{s}-c",1+.012*t,800,560);R.waves("{s}",t,6,560,70);R.fog("{s}",t);R.set("{s}-g",{{opacity:R.flick(t)}});R.face("{s}o",t,{{look:.9,seed:2,brow:-6}});R.set("{s}-b",{{transform:`translate(${{Math.sin(t*1.6)*12}} ${{Math.sin(t*1.5)*8}})`}});R.set("{s}-oar",{{transform:`rotate(${{Math.sin(t*1.6)*5}} 850 500)`}});R.card("{s}-1",t,{c.f('L13',.1):.2f});R.card("{s}-2",t,{c.f('L13',.66):.2f})}});'''
    return svg,f'<div class="card" id="{s}-1" style="left:1080px;top:130px">Bốn chục năm chèo đò</div><div class="card vang" id="{s}-2" style="left:1080px;top:240px">Một cái tật</div>',js

# 10 tự bỏ xu
@phim.canh('tat',tu='L14')
def tat(c):
    s=c.id;bk,fr=tin(s,800,660,1.3);moc=c.ev('drop')
    svg=defs(s)+f'<g id="{s}-c">'+planks(s)+glow(s,1150,240,1100)+bk+coin(s+'-o',0,0,82)+fr+hand(s+'-h',NV['sau']['ao'],'#C99669')+'</g>'+vg(s)
    js=f'''const c={moc:.3f};R.scene("{s}",D,t=>{{const go=R.e(t,.5,1.5),aw=R.e(t,c+.15,.8),x=1960-1080*go+760*aw,y=230+Math.sin(t*2)*5-40*aw,k=R.cl((t-c+.2)/.2);R.cam("{s}-c",1+.014*t,820,520);R.set("{s}-g",{{opacity:R.flick(t)}});R.set("{s}-h",{{transform:`translate(${{x}} ${{y}}) rotate(-5)`}});R.set("{s}-o",{{opacity:t>c+.03?0:1,transform:`translate(${{t<c-.2?x-24:x-24-60*k}} ${{y+4+k*k*230}}) rotate(${{k*70}})`}});R.card("{s}-1",t,{c.f('L14',.08):.2f});R.card("{s}-2",t,{c.f('L14',.62):.2f})}});'''
    return svg,f'<div class="card" id="{s}-1" style="left:130px;top:130px">Đò của ông</div><div class="card vang" id="{s}-2" style="left:130px;top:240px">Ông vẫn bỏ xu</div>',js

# 11 Tín hỏi
@phim.canh('hoi',tu='L15')
def hoi(c):
    s=c.id
    svg=defs(s)+bg(s)+glow(s,300,200,760)+bust(s+'p','tin',1230,500,3,s)+coin(s+'-o',560,470,150)+vg(s)
    js=f'''const k={c.talk('L15')};R.scene("{s}",D,t=>{{R.set("{s}-g",{{opacity:R.flick(t)*.75}});R.face("{s}p",t,{{talk:k,look:-.9,seed:1,brow:-14}});R.set("{s}-o",{{opacity:R.e(t,.1,.3),transform:`translate(560 ${{470+Math.sin(t*2)*9}}) scale(${{Math.cos(R.e(t,.1,1.4)*6.283).toFixed(3)}} 1)`}});R.pop("{s}-n",t,{c.f('L15',.6):.2f})}});'''
    return svg,f'<div id="{s}-n" class="so" style="left:700px;width:160px;top:350px;text-align:center">?</div>',js

# 12 + 14 chỗ trống ở mũi đò
def cho_trong(c,dent=None):
    s=c.id
    svg=defs(s)+f'<g id="{s}-c">'+river(s,hor=430)+glow(s,480,330,820)+f'<g id="{s}-b">'+lantern(430,900,1.9)+f'<path d="M-200,760 H900 C1300,740 1560,600 1800,300 L1850,330 C1680,800 1400,1000 1000,1060 H-200Z" fill="#5A3A24" {ST}/><path d="M-200,880 H920 C1260,860 1500,740 1700,520" fill="none" stroke="#351F12" stroke-width="8"/><path d="M640,690 H1180 L1220,740 H600Z" fill="#7A5434" {ST}/><ellipse id="{s}-pu" cx="910" cy="800" rx="0" ry="0" fill="#7FB0B5" opacity=".55"/><path id="{s}-cl" fill="url(#{s}-kr)" {ST}/>'+''.join(f'<path id="{s}-d{i}" d="M0,-16 Q12,4 0,14 Q-12,4 0,-16Z" fill="#A9D3D6" stroke="{K}" stroke-width="3" opacity="0"/>' for i in range(3))+'</g>'+fogs(s)+'</g>'+f'<rect id="{s}-red" width="1920" height="1080" fill="#04090C" opacity="0"/>'+vg(s)
    dt=99 if dent is None else dent;z0,z1=(1.0,.05) if dent is None else (1.28,.05)
    js=f'''const d={dt:.3f};R.scene("{s}",D,t=>{{const g=R.e(t,d,.35),q=62*g;R.cam("{s}-c",{z0}+{z1}*t,910,650);R.waves("{s}",t,6,490,80);R.fog("{s}",t);R.set("{s}-g",{{opacity:R.flick(t)*(1-.35*g)}});R.set("{s}-b",{{transform:`translate(0 ${{Math.sin(t*1.3)*6+g*10}})`}});R.set("{s}-cl",{{d:`M690,612 C780,${{606}} 820,${{606+q*1.5}} 910,${{608+q*1.5}} C1000,${{606+q*1.5}} 1040,606 1130,612 L1158,${{770+Math.sin(t*1.7)*4}} Q910,${{790+Math.sin(t*1.2)*5}} 662,${{770+Math.sin(t*1.5)*4}}Z`}});for(let i=0;i<3;i++){{const k=(t-d-.55-i*.24)/.3;R.set("{s}-d"+i,{{opacity:k>0&&k<1?1:0,transform:`translate(${{850+i*62}} ${{784+k*k*60}})`}})}}const u=R.e(t,d+.8,.6);R.set("{s}-pu",{{rx:120*u,ry:15*u,cy:846}});R.set("{s}-red",{{opacity:R.e(t,D-.28,.26)*{0 if dent is None else 1}}})}});'''
    return svg,'',js

@phim.canh('mui',tu='L16')
def mui(c): return cho_trong(c)

# 13 ông Sáu trả lời
@phim.canh('dap',tu='L17')
def dap(c):
    s=c.id
    svg=defs(s)+bg(s)+glow(s,1560,240,760)+bust(s+'p','sau',860,480,3.1,s)+vg(s)
    js=f'''const k={c.talk('L17')};R.scene("{s}",D,t=>{{R.set("{s}-g",{{opacity:R.flick(t)*.6}});R.face("{s}p",t,{{talk:k,look:1,brow:-14}})}});'''
    return svg,'',js

@phim.canh('mui2',tu='L17',sau=.12)
def mui2(c): return cho_trong(c,c.ev('dent'))

phim.xuat()
