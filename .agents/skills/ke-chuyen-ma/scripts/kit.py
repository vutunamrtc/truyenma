"""Bộ vẽ chuyện ma: bối cảnh, nhân vật, đạo cụ, và lớp Phim ghép cảnh theo giọng. Xem references/hinh-anh.md"""
import json,html,shutil
from pathlib import Path
K='#14100C';ST=f'stroke="{K}" stroke-width="6" stroke-linejoin="round" stroke-linecap="round"'
FONT='''@font-face{font-family:"The";src:local("Segoe UI Bold"),local("SegoeUI-Bold"),url("assets/fonts/BeVietnamPro-Bold.ttf");font-weight:700}
@font-face{font-family:"So";src:local("Palatino Linotype Bold"),local("PalatinoLinotype-Bold"),url("assets/fonts/BeVietnamPro-Bold.ttf");font-weight:700}'''
CSS=FONT+'''
#root{position:absolute;inset:0;overflow:hidden;background:#080706}
svg{position:absolute;left:0;top:0;width:100%;height:100%}
.card{position:absolute;font:700 42px/1.25 "The",sans-serif;padding:14px 28px;border-radius:10px;border:5px solid #14100C;color:#14100C;background:#EFE4C8;opacity:0;white-space:nowrap}
.do{background:#A32A1C;color:#FFF3E2}.vang{background:#F2C765}.xanh{background:#BFE0D2}
.so{position:absolute;font:700 230px/1 "So",serif;color:#F2C765;opacity:0;-webkit-text-stroke:5px #14100C;paint-order:stroke fill}
.sodo{color:#E8503A}'''
def lg(i,*st,**k): return f'<linearGradient id="{i}" x1="0" y1="0" x2="{k.get("x2",0)}" y2="{k.get("y2",1)}">'+''.join(f'<stop offset="{o}" stop-color="{c}" stop-opacity="{a}"/>' for o,c,a in st)+'</linearGradient>'
def rg(i,*st,cx=.5,cy=.5,r=.5): return f'<radialGradient id="{i}" cx="{cx}" cy="{cy}" r="{r}">'+''.join(f'<stop offset="{o}" stop-color="{c}" stop-opacity="{a}"/>' for o,c,a in st)+'</radialGradient>'
def defs(s): return '<defs>'+rg(s+'-vg',(0,'#000',0),(.62,'#000',.12),(1,'#000',.82),r=.72)+rg(s+'-gl',(0,'#FFD084',.75),(.35,'#F0A544',.33),(1,'#F0A544',0))+rg(s+'-fg',(0,'#A9BFC4',.22),(1,'#A9BFC4',0))+f'''<pattern id="{s}-kr" width="44" height="44" patternUnits="userSpaceOnUse"><rect width="44" height="44" fill="#ECE5D4"/><path d="M0 0H22V22H0ZM22 22H44V44H22Z" fill="#20262B"/><path d="M22 0H44V22H22ZM0 22H22V44H0Z" fill="#7C8080"/></pattern>'''+lg(s+'-sn',(0,'#071320',1),(1,'#1D4152',1))+lg(s+'-nn',(0,'#12313D',1),(1,'#050D13',1))+lg(s+'-sd',(0,'#8E3F3A',1),(.55,'#DE7F45',1),(1,'#F6C27A',1))+lg(s+'-nd',(0,'#B96F4C',1),(1,'#2B2A37',1))+rg(s+'-br',(0,'#4A3322',1),(1,'#140D08',1),r=.75)+'</defs>'
vg=lambda s:f'<rect width="1920" height="1080" fill="url(#{s}-vg)"/>'
def river(s,dusk=False,hor=560):
    a,b=('sd','nd') if dusk else ('sn','nn');tr='#33282C' if dusk else '#06110F'
    x=f'<rect x="-200" y="-200" width="2320" height="{hor+200}" fill="url(#{s}-{a})"/>'
    x+= '<circle cx="470" cy="455" r="74" fill="#FFE0A0"/>' if dusk else '<circle cx="1500" cy="170" r="54" fill="#D5DDD0"/><circle cx="1480" cy="158" r="50" fill="#0C1E2C" opacity=".55"/>'+''.join(f'<circle cx="{(i*397)%1900}" cy="{(i*173)%360+20}" r="{1.5+i%3*.7}" fill="#DDE8E4" opacity="{.25+i%4*.15}"/>' for i in range(34))
    d=f'M-200,{hor}';
    for i in range(33):
        h=12+((i*53)%7)*4;d+=f'Q{-200+i*72+18},{hor-h-20} {-200+i*72+36},{hor-h}T{-200+(i+1)*72},{hor-14}'
    x+=f'<path d="{d}V{hor+8}H-200Z" fill="{tr}"/>'
    for px in (160,1240,1700): # dừa nước
        x+=''.join(f'<path d="M{px},{hor} q{dx*.35:.0f},{-dy} {dx},{-dy*.72:.0f}" fill="none" stroke="{tr}" stroke-width="11" stroke-linecap="round"/>' for dx,dy in((-88,110),(-45,150),(4,165),(52,148),(92,104)))
    x+=f'<rect x="-200" y="{hor}" width="2320" height="{1300-hor}" fill="url(#{s}-{b})"/>'
    x+=''.join(f'<path id="{s}-w{i}" fill="none" stroke="{"#F2C99A" if dusk else "#5E8C95"}" stroke-width="{2.5+i*.7}" opacity="{.5-.05*i}"/>' for i in range(6));return x
fogs=lambda s:''.join(f'<ellipse id="{s}-f{i}" cx="{[300,1100,1750][i]}" cy="{[600,680,580][i]}" rx="620" ry="{[90,120,80][i]}" fill="url(#{s}-fg)"/>' for i in range(3))
# Nhân vật: tên -> kiểu đầu, màu áo, màu da. Thêm người mới bằng nhan_vat().
KIEU=('sau','tin','che','vo','chong','linh','thay','co')
NV={k:dict(kieu=k,ao=a,da={'co':'#D9CDB9','sau':'#C99669'}.get(k,'#E2B384')) for k,a in dict(sau='#6A4A35',tin='#2F6F73',che='#7B3F55',vo='#A8483C',chong='#39465F',linh='#55653F',thay='#D8D2C2',co='#3B2F4A').items()}
def nhan_vat(ten,kieu,ao,da='#E2B384'):
    """kieu: sau (ông già hói, râu bạc, khăn rằn) | tin (trai trẻ) | che (nón lá) | vo (phụ nữ tóc ngắn) | chong (đàn ông) | linh (nón vải) | thay (tóc bạc, đeo kính) | co (tóc dài, da tái)"""
    assert kieu in KIEU,f'kieu phải thuộc {KIEU}';NV[ten]=dict(kieu=kieu,ao=ao,da=da)
def head(p,k):
    sk=NV[k]['da'];k=NV[k]['kieu']
    x=f'<g id="{p}-hd">'
    if k=='co': x+=f'<path d="M-82,-10 C-96,60 -84,110 -62,128 L62,128 C84,110 96,60 82,-10Z" fill="#15151A" {ST}/>'
    x+=f'<path d="M-74,-14 C-74,-74 -40,-86 0,-86 C40,-86 74,-74 74,-14 C74,38 48,68 0,68 C-48,68 -74,38 -74,-14Z" fill="{sk}" {ST}/>'
    if k!='linh' and k!='che': x+=f'<ellipse cx="-76" cy="2" rx="12" ry="17" fill="{sk}" {ST}/><ellipse cx="76" cy="2" rx="12" ry="17" fill="{sk}" {ST}/>' if k!='co' else ''
    hair={'tin':('#17171B','M-78,-18 C-84,-92 -36,-104 6,-100 C50,-104 86,-78 78,-18 C62,-28 56,-50 44,-56 C22,-40 -8,-44 -22,-60 C-34,-40 -62,-40 -78,-18Z'),'chong':('#2A211C','M-78,-22 C-80,-92 -30,-100 0,-98 C40,-100 82,-84 78,-22 C50,-56 -50,-56 -78,-22Z'),'vo':('#1C1618','M-80,10 C-92,-90 -34,-102 0,-100 C40,-102 92,-86 80,10 C66,-10 62,-44 0,-58 C-62,-44 -66,-10 -80,10Z'),'thay':('#8F8B84','M-78,-18 C-80,-88 -30,-96 0,-94 C40,-96 82,-80 78,-18 C64,-52 -62,-56 -78,-18Z'),'co':('#15151A','M-80,14 C-90,-90 -34,-100 0,-98 C40,-100 90,-86 80,14 C70,-20 40,-50 0,-66 C-40,-50 -70,-20 -80,14Z')}
    if k in hair: x+=f'<path d="{hair[k][1]}" fill="{hair[k][0]}" {ST}/>'
    if k=='sau': x+=f'<path d="M-80,-6 C-84,-40 -76,-52 -62,-56 L-60,-16Z M80,-6 C84,-40 76,-52 62,-56 L60,-16Z" fill="#E6E3DA" {ST}/><path d="M-34,-62 H34 M-26,-50 H26" stroke="#8E6240" stroke-width="4" stroke-linecap="round"/><path d="M-26,50 C-24,96 -10,112 0,116 C10,112 24,96 26,50 C10,60 -10,60 -26,50Z" fill="#E6E3DA" {ST}/><path d="M-52,14 q8,12 4,22 M52,14 q-8,12 -4,22" fill="none" stroke="#8E6240" stroke-width="4" stroke-linecap="round"/>'
    if k=='linh': x+=f'<path d="M-82,-34 C-80,-100 -30,-108 0,-108 C30,-108 80,-100 82,-34Z" fill="#4C5B3A" {ST}/><path d="M-94,-36 H94 Q90,-18 60,-22 H-60 Q-90,-18 -94,-36Z" fill="#3D4A2F" {ST}/>'
    br='#D8D4C8' if k=='sau' else '#2A211C'
    x+=f'<ellipse id="{p}-el" cx="-30" cy="-6" rx="8" ry="11" fill="{K}"/><ellipse id="{p}-er" cx="30" cy="-6" rx="8" ry="11" fill="{K}"/>'
    x+=f'<path id="{p}-bl" d="M-46,-34 H-16" stroke="{br}" stroke-width="{9 if k=="sau" else 6}" stroke-linecap="round"/><path id="{p}-br" d="M16,-34 H46" stroke="{br}" stroke-width="{9 if k=="sau" else 6}" stroke-linecap="round"/>'
    if k=='thay': x+='<g fill="none" stroke="#14100C" stroke-width="5"><circle cx="-30" cy="-5" r="21"/><circle cx="30" cy="-5" r="21"/><path d="M-9,-5H9"/></g>'
    x+=f'<path id="{p}-mc" d="M-14,36 H14" stroke="{K}" stroke-width="6" stroke-linecap="round"/><ellipse id="{p}-mo" cx="0" cy="37" rx="13" ry="12" fill="#5E1D18" stroke="{K}" stroke-width="5" opacity="0"/>'
    if k=='che': x+=f'<path d="M-128,-30 L0,-142 L128,-30 Q0,2 -128,-30Z" fill="#D8BC7E" {ST}/><path d="M-84,-42 L0,-136 L84,-42 M-40,-34 L0,-136 L40,-34" fill="none" stroke="#9A7F4B" stroke-width="3"/>'
    return x+'</g>'
def limb(d,c): return f'<path d="{d}" fill="none" stroke="{K}" stroke-width="34" stroke-linecap="round"/><path d="{d}" fill="none" stroke="{c}" stroke-width="23" stroke-linecap="round"/>'
def person(p,k,x,y,s=1,arms=('M-46,-150 Q-70,-110 -62,-76','M46,-150 Q70,-110 62,-76'),legs=True,sid=''):
    c=NV[k]['ao'];k0=k;k=NV[k]['kieu'];o=f'<g transform="translate({x} {y}) scale({s})">'
    if legs: o+=limb('M-20,-60 V-10','#26242A')+limb('M20,-60 V-10','#26242A')
    o+=f'<path d="M-40,-176 Q0,-188 40,-176 Q58,-110 54,-46 Q0,-34 -54,-46 Q-58,-110 -40,-176Z" fill="{c}" {ST}/>'
    o+=''.join(limb(a,c) for a in arms)
    if k=='sau': o+=f'<path d="M-44,-180 Q0,-150 44,-180 L40,-156 Q0,-126 -40,-156Z M18,-148 L44,-88 L16,-84 L6,-140Z" fill="url(#{sid}-kr)" stroke="{K}" stroke-width="5"/>'
    return o+f'<g transform="translate(0 -236)">{head(p,k0)}</g></g>'
def bust(p,k,x,y,s,sid):
    c=NV[k]['ao'];k0=k;k=NV[k]['kieu'];o=f'<g transform="translate({x} {y}) scale({s})"><path d="M-54,56 Q-128,76 -150,330 H150 Q128,76 54,56Z" fill="{c}" {ST}/>'
    if k=='sau': o+=f'<path d="M-66,60 Q0,118 66,60 L74,98 Q0,158 -74,98Z M30,112 L74,250 L24,256 L4,128Z" fill="url(#{sid}-kr)" {ST}/>'
    else: o+=f'<path d="M-30,60 L0,104 L30,60" fill="none" {ST}/><path d="M0,104 V330" {ST}/>'
    return o+head(p,k0)+'</g>'
def coin(i,x,y,r,old=False,extra=''):
    a,b=('#86A79A','#4F6F66') if old else ('#E0AE4C','#A87728');q=r*.24
    return f'<g id="{i}" transform="translate({x} {y})" {extra}><circle r="{r}" fill="{a}" stroke="{K}" stroke-width="5"/><circle r="{r*.76:.1f}" fill="none" stroke="{b}" stroke-width="4"/><rect x="{-q}" y="{-q}" width="{2*q}" height="{2*q}" fill="#2A1B10" stroke="{b}" stroke-width="3"/><path d="M{-r*.55:.1f},{-r*.5:.1f} A{r*.75:.1f},{r*.75:.1f} 0 0 1 {-r*.05:.1f},{-r*.74:.1f}" fill="none" stroke="#FFF1C4" stroke-width="5" stroke-linecap="round" opacity=".6"/>'+(f'<path d="M{r*.62:.1f},{-r*.8:.1f} L{r*.5:.1f},{-r*.52:.1f} L{r*.82:.1f},{-r*.58:.1f}Z" fill="#1B120B"/>' if old else '')+'</g>'
def planks(s):
    x=f'<rect width="1920" height="1080" fill="#5B3D25"/>'
    for i in range(7):
        y=i*160-20;x+=f'<rect x="-10" y="{y}" width="1940" height="160" fill="{["#5E4028","#573A23","#644529"][i%3]}" stroke="#21140B" stroke-width="7"/>'
        x+=''.join(f'<path d="M{(j*521+i*210)%1900-200},{y+30+j*24} q180,{-12+j*7} 420,0" fill="none" stroke="#3D2715" stroke-width="3" opacity=".7"/>' for j in range(5))
        x+=f'<circle cx="{(i*611)%1800+60}" cy="{y+80}" r="8" fill="#1C110A"/>'
    return x
glow=lambda s,x,y,r:f'<circle id="{s}-g" cx="{x}" cy="{y}" r="{r}" fill="url(#{s}-gl)"/>'
def boat(s,seat=True):
    x=''
    if seat: x+=f'<path id="{s}-cl" d="M392,-128 Q445,-128 498,-128 L506,-78 H384Z" fill="url(#{s}-kr)" stroke="{K}" stroke-width="5"/>'
    return x+f'<path d="M-690,-160 C-590,-40 -480,10 -300,16 H320 C480,10 590,-40 720,-196 C610,-108 480,-92 320,-88 H-300 C-480,-92 -590,-108 -690,-160Z" fill="#5A3A24" {ST}/><path d="M-560,-68 C-470,-40 -400,-34 -300,-32 H320 C420,-34 500,-44 590,-84" fill="none" stroke="#351F12" stroke-width="6"/>'
def lantern(x,y,s=1): return f'<g transform="translate({x} {y}) scale({s})"><path d="M0,0 V-300" stroke="{K}" stroke-width="16"/><path d="M0,0 V-300" stroke="#6B4A2D" stroke-width="7"/><path d="M0,-296 H46 V-270" fill="none" stroke="{K}" stroke-width="6"/><rect x="24" y="-270" width="44" height="62" rx="10" fill="#FFD27A" {ST}/><path d="M22,-270 H70 M22,-208 H70" stroke="{K}" stroke-width="11" stroke-linecap="round"/></g>'
def tin(s,x,y,k=1):
    back=f'<g transform="translate({x} {y}) scale({k})"><ellipse cx="0" cy="214" rx="220" ry="46" fill="#000" opacity=".4"/><ellipse cx="0" cy="-150" rx="170" ry="48" fill="#17110D" {ST}/></g>'
    front=f'<g transform="translate({x} {y}) scale({k})"><path d="M-170,-150 V170 A170,48 0 0 0 170,170 V-150 A170,48 0 0 1 -170,-150Z" fill="#7F8782" {ST}/><path d="M-170,-60 A170,48 0 0 0 170,-60 V70 A170,48 0 0 1 -170,70Z" fill="#9A4B33" stroke="{K}" stroke-width="5"/><path d="M-140,-96 V150" stroke="#C9D0C8" stroke-width="12" opacity=".5" stroke-linecap="round"/><path d="M60,128 q30,-22 60,-6 q-8,34 -50,40Z M-60,96 q24,12 10,40 q-28,-4 -10,-40Z" fill="#6B3D22" opacity=".75"/><path d="M-170,-150 A170,48 0 0 0 170,-150" fill="none" stroke="#C9D0C8" stroke-width="7" transform="translate(0 7)" opacity=".7"/></g>'
    return back,front
def hand(i,c,skin,extra=''): return f'<g id="{i}" {extra}><path d="M120,-60 L1300,-190 V130 L120,64Z" fill="{c}" {ST}/><path d="M120,-66 q28,66 0,136" fill="none" {ST}/><path d="M124,-46 C60,-62 10,-52 -34,-30 C-56,-18 -44,6 -18,2 L24,-4 M124,52 C70,64 20,56 -26,34 C-48,22 -36,0 -10,8 L30,18 M124,-46 V52" fill="{skin}" {ST}/><path d="M20,-6 Q60,6 30,20" fill="{skin}" stroke="none"/></g>'

bg=lambda s:f'<rect width="1920" height="1080" fill="url(#{s}-br)"/>'   # nền nâu tối cho cận mặt
def ground(s,mode='dem',hor=560):
    """Đồng đất / gò mả / sân. mode: dem | chieu | sang. Nhân vật đứng ở y khoảng 860."""
    sky={'dem':'sn','chieu':'sd','sang':'ss'}[mode];g0,g1,tr={'dem':('#16241F','#070B0A','#06110F'),'chieu':('#6B5A35','#2C2618','#33282C'),'sang':('#7D9160','#4A5B3A','#3D5A48')}[mode]
    x=f'<defs>{lg(s+"-ss",(0,"#A9C3C4",1),(1,"#E9E2C6",1))}{lg(s+"-gd",(0,g0,1),(1,g1,1))}</defs>'+river(s,mode=='chieu',hor)
    if mode=='sang': x=x.replace(f'url(#{s}-sn)',f'url(#{s}-ss)').replace('#06110F',tr)
    x+=f'<rect x="-200" y="{hor}" width="2320" height="{1300-hor}" fill="url(#{s}-gd)"/>'
    return x+''.join(f'<path d="M{(i*311)%2000-40},{hor+50+(i*97)%420} q-6,-26 -16,-34 M{(i*311)%2000-40},{hor+50+(i*97)%420} q2,-30 0,-42 M{(i*311)%2000-40},{hor+50+(i*97)%420} q8,-24 18,-32" fill="none" stroke="{tr}" stroke-width="5" stroke-linecap="round" opacity=".8"/>' for i in range(26))
def grave(x,y,k=1,stone=True): return f'<g transform="translate({x} {y}) scale({k})"><ellipse cx="0" cy="0" rx="230" ry="62" fill="#5A4630" {ST}/>'+(f'<path d="M-52,-20 V-150 Q0,-196 52,-150 V-20Z" fill="#8B8F8A" {ST}/><path d="M-26,-122 H26 M-26,-94 H26 M-18,-66 H18" stroke="#4E524E" stroke-width="6" stroke-linecap="round"/>' if stone else '')+'</g>'
def house(x,y,k=1,light=True):
    """Nhà lá nhìn từ ngoài, (x,y) là chân nhà."""
    return f'<g transform="translate({x} {y}) scale({k})"><rect x="-260" y="-230" width="520" height="230" fill="#4C3523" {ST}/>'+''.join(f'<path d="M{i},-230 V0" stroke="#332215" stroke-width="4"/>' for i in range(-200,260,60))+f'<rect x="-60" y="-180" width="120" height="180" fill="{"#F0B75A" if light else "#0C0907"}" {ST}/><rect x="120" y="-170" width="90" height="80" fill="{"#D99B45" if light else "#0C0907"}" {ST}/><path d="M165,-170 V-90 M120,-130 H210" stroke="{K}" stroke-width="6"/><path d="M-330,-210 L-190,-400 H190 L330,-210Z" fill="#8A6B3C" {ST}/>'+''.join(f'<path d="M{-300+i*60},-214 L{-180+i*36},-396" stroke="#5E4624" stroke-width="5"/>' for i in range(11))+'</g>'
def room(s,window=True):
    """Trong nhà gỗ. Sàn bắt đầu ở y=820. Cửa sổ ở (1500,330)."""
    x='<rect x="-100" y="-100" width="2120" height="1300" fill="#3E2C1E"/>'+''.join(f'<path d="M{i},-100 V820" stroke="#21150D" stroke-width="7"/>' for i in range(40,1920,150))+f'<rect x="-100" y="820" width="2120" height="400" fill="#5B3D25" {ST}/>'+''.join(f'<path d="M-100,{y} H2020" stroke="#2E1D11" stroke-width="6"/>' for y in(880,955,1045))
    if window: x+=f'<rect x="1360" y="190" width="280" height="280" fill="url(#{s}-sn)" {ST}/><circle cx="1560" cy="260" r="30" fill="#D5DDD0"/><path d="M1500,190 V470 M1360,330 H1640" stroke="{K}" stroke-width="20"/><path d="M1500,190 V470 M1360,330 H1640" stroke="#6B4A2D" stroke-width="10"/>'
    return x
def altar(x,y,k=1): return f'<g transform="translate({x} {y}) scale({k})"><path d="M-240,-150 H240 V-118 H-240Z M-210,-118 V0 H-180 V-118 M180,-118 V0 H210 V-118" fill="#6E2B1E" {ST}/><rect x="-62" y="-330" width="124" height="160" fill="#C9B88F" {ST}/><rect x="-46" y="-314" width="92" height="128" fill="#39332B"/><ellipse cx="0" cy="-262" rx="22" ry="28" fill="#A99A80"/><path d="M-40,-186 Q0,-240 40,-186Z" fill="#A99A80"/><path d="M116,-150 q-14,-50 24,-50 q38,0 24,50Z" fill="#B0894A" {ST}/><path d="M132,-200 V-262 M140,-200 V-270 M150,-200 V-258" stroke="#B5432F" stroke-width="5"/><circle cx="132" cy="-264" r="5" fill="#FFB347"/><circle cx="140" cy="-272" r="5" fill="#FFB347"/><circle cx="150" cy="-260" r="5" fill="#FFB347"/></g>'
def door(i,x,y,k=1): return f'<g transform="translate({x} {y}) scale({k})"><rect x="-150" y="-520" width="300" height="520" fill="#050403" {ST}/><g id="{i}"><rect x="-150" y="-520" width="300" height="520" fill="#6B4A2D" {ST}/><path d="M-50,-520 V0 M50,-520 V0" stroke="#3A2517" stroke-width="6"/><circle cx="116" cy="-250" r="13" fill="#C9A24A" {ST}/></g></g>'
def the(i,x,y,chu,mau='',co=None): return f'<div class="card {mau}" id="{i}" style="left:{x}px;top:{y}px{";font-size:%dpx"%co if co else ""}">{chu}</div>'
def so(i,x,y,chu='',co=230,do=False,w=460): return f'<div class="so{" sodo" if do else ""}" id="{i}" style="left:{x}px;width:{w}px;top:{y}px;font-size:{co}px;text-align:center">{chu}</div>'

class Canh:
    """Đưa cho hàm vẽ. Mọi mốc trả về đều tính từ đầu cảnh."""
    def __init__(self,phim,id,a): self.phim,self.id,self.a=phim,id,a
    def f(self,l,x=0): o=self.phim.T[l];return round(o['start']+(o['end']-o['start'])*x-self.a,3)
    def ev(self,n):
        if n not in self.phim.EV: raise SystemExit(f"Cảnh {self.id}: không có mốc '{n}'. Đặt name cho hiệu ứng trong lines.json rồi chạy lại audio.py.")
        v=self.phim.EV[n];return [round(q-self.a,3) for q in v] if isinstance(v,list) else round(v-self.a,3)
    def talk(self,l): return json.dumps([self.f(l),self.phim.T[l]['env']])

class Phim:
    def __init__(self,root,ten='Chuyện ma'):
        self.P=Path(root).resolve();f=self.P/'script/timeline.json'
        if not f.exists(): raise SystemExit('Chưa có timeline.json. Chạy audio.py trước.')
        TL=json.loads(f.read_text('utf-8'));self.L=TL['lines'];self.T={l['id']:l for l in self.L};self.EV=TL['ev'];self.D=TL['duration'];self.ten=ten;self.C=[]
    def canh(self,id,tu,sau=None):
        """Cảnh bắt đầu 0,12s trước câu `tu`. sau=0.12: bắt đầu 0,12s SAU khi câu `tu` đọc xong."""
        def w(fn):
            if tu not in self.T: raise SystemExit(f'Cảnh {id}: không có câu {tu}')
            a=0 if not self.C else (self.T[tu]['end']+sau if sau is not None else self.T[tu]['start']-.12)
            if self.C and a<=self.C[-1][1]: raise SystemExit(f'Cảnh {id} bắt đầu trước cảnh liền trước.')
            if id in [c[0] for c in self.C]+['main','captions']: raise SystemExit(f'Tên cảnh {id} bị trùng.')
            self.C.append((id,round(a,3),fn));return fn
        return w
    def _br(self,x):
        x=html.escape(x,quote=False)
        if len(x)<=46: return x
        w=x.split();b=min(range(1,len(w)),key=lambda i:abs(len(' '.join(w[:i]))-len(x)/2)-(14 if w[i-1][-1] in ',.:?' else 0));return ' '.join(w[:b])+'<br>'+' '.join(w[b:])
    def xuat(self):
        P,D,L=self.P,self.D,self.L;(P/'compositions').mkdir(exist_ok=True);shutil.copytree(Path(__file__).resolve().parent.parent/'assets/fonts',P/'assets/fonts',dirs_exist_ok=True)
        for f in (P/'compositions').glob('*.html'): f.unlink()
        host='';info=[];ends=[c[1] for c in self.C[1:]]+[D]
        for (i,a,fn),b in zip(self.C,ends):
            d=round(b-a,3);svg,h,js=fn(Canh(self,i,a));info.append((i,a,b))
            (P/f'compositions/{i}.html').write_text(f'<template>\n<style>{CSS}</style>\n<div id="root" data-composition-id="{i}" data-width="1920" data-height="1080" data-duration="{d}">\n<svg viewBox="0 0 1920 1080" data-layout-ignore>{svg}</svg>\n{h}\n</div>\n<script>\n{{const D={d};\n{js}\n}}\n</script>\n</template>\n','utf-8')
            host+=f'<div id="{i}" data-composition-id="{i}" data-composition-src="compositions/{i}.html" data-start="{a}" data-duration="{d}" data-track-index="1" data-track-kind="graphics" data-width="1920" data-height="1080" style="z-index:1"></div>\n'
        cap=''
        for n,l in enumerate(L):
            a=max(0,l['start']-.1);b=L[n+1]['start']-.1 if n+1<len(L) and L[n+1]['start']-l['end']<.75 else min(D,l['end']+.45)
            cap+=f'<div class="clip cap" id="cap-{l["id"]}" data-start="{a:.3f}" data-duration="{b-a:.3f}" data-track-index="1"><span>{self._br(l["text"])}</span></div>\n'
        (P/'compositions/captions.html').write_text(f'<template>\n<style>{FONT}\n#root{{position:absolute;inset:0}}\n.cap{{position:absolute;left:260px;width:1400px;bottom:64px;text-align:center}}\n.cap span{{display:inline-block;font:700 50px/1.3 "The",sans-serif;color:#fff;background:rgba(6,6,6,.82);padding:8px 24px;border-radius:8px}}</style>\n<div id="root" data-composition-id="captions" data-width="1920" data-height="1080" data-duration="{D}" data-no-timeline>\n{cap}</div>\n</template>\n','utf-8')
        host+=f'<div id="captions" data-composition-id="captions" data-composition-src="compositions/captions.html" data-start="0" data-duration="{D}" data-track-index="2" data-track-kind="captions" data-no-timeline data-width="1920" data-height="1080" style="z-index:5"></div>\n'
        aud=''.join(f'<audio id="{n}" src="assets/audio/{n}.wav" data-start="0" data-duration="{D}" data-track-index="{3+i}" data-volume="1"></audio>\n' for i,n in enumerate(('voice','bed','sfx')))
        (P/'index.html').write_text(f'<!doctype html>\n<html lang="vi"><head><meta charset="utf-8"><title>{html.escape(self.ten)}</title>\n<script src="assets/gsap.min.js"></script><script src="assets/rig.js"></script>\n<style>html,body{{margin:0;background:#000}}#main{{position:relative;width:1920px;height:1080px;overflow:hidden}}</style></head><body>\n<div id="main" data-composition-id="main" data-start="0" data-duration="{D}" data-width="1920" data-height="1080">\n{host}{aud}</div>\n<script>window.__timelines=window.__timelines||{{}};window.__timelines["main"]=gsap.timeline({{paused:true}});</script>\n</body></html>\n','utf-8')
        (P/'hyperframes.json').write_text(json.dumps(dict(name=P.name,entry='index.html',width=1920,height=1080,fps=30)))
        (P/'script/scenes.json').write_text(json.dumps(info))
        print(f'{len(info)} cảnh, {D:.1f}s');[print(f'  {i:10s} {a:7.2f} -> {b:7.2f}  ({b-a:.1f}s)') for i,a,b in info]
