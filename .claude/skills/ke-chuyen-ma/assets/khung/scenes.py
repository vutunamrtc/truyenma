"""Các cảnh của tập. Dựng bằng: python <skill>/scripts/build.py <thư mục dự án>
Đây là truyện mẫu ngắn để thấy cách làm. Thay bằng cảnh của truyện mới."""
from kit import *
phim=Phim(__file__.replace('\\','/').rsplit('/',1)[0],'Ba tiếng gõ')
nhan_vat('tam','tin','#7A4B3A')      # người kể
nhan_vat('bay','thay','#4B5A52')     # ông Bảy

@phim.canh('nha',tu='L01')           # toàn cảnh, máy đẩy vào chậm
def nha(c):
    s=c.id
    svg=defs(s)+f'<g id="{s}-c">'+ground(s,'dem',620)+glow(s,1180,700,520)+house(1180,840,1.25)+grave(420,880,.8)+fogs(s)+'</g>'+vg(s)
    js=f'''R.scene("{s}",D,t=>{{R.cam("{s}-c",1+.015*t,1180,700);R.fog("{s}",t);R.set("{s}-g",{{opacity:R.flick(t)}});R.card("{s}-1",t,{c.f('L01',.55)})}});'''
    return svg,the(f'{s}-1',150,130,'Khuya nghe gõ cửa: đếm'),js

def trong_nha(s,cua=''): return defs(s)+f'<g id="{s}-c">'+room(s)+glow(s,640,520,820)+altar(560,860,1.15)+door(f'{s}-cua',1130,832,1.02)

@phim.canh('hai',tu='L02')
def hai(c):
    s=c.id
    svg=trong_nha(s)+'</g>'+vg(s)
    js=f'''const G={c.ev('go2')};R.scene("{s}",D,t=>{{let n=0,sh=0;G.forEach((g,i)=>{{if(t>=g){{n=i+1;sh+=Math.sin((t-g)*90)*4*Math.exp(-(t-g)*14)}}}});R.cam("{s}-c",1.02,960,540);R.set("{s}-cua",{{transform:`translate(${{sh}} 0)`}});R.set("{s}-g",{{opacity:R.flick(t)}});R.$("{s}-n").textContent=n||"";R.pop("{s}-n",t,n?G[n-1]:99)}});'''
    return svg,so(f'{s}-n',1390,480,'',300),js

@phim.canh('ba',tu='L03')            # điểm lật: số đỏ, nền ngả đỏ, máy đẩy tới cửa
def ba(c):
    s=c.id
    svg=trong_nha(s)+person(s+'t','tam',860,960,1.25)+'</g>'+f'<rect id="{s}-red" width="1920" height="1080" fill="#7A1009" opacity="0"/>'+vg(s)
    js=f'''const G={c.ev('go3')};R.scene("{s}",D,t=>{{let n=0,sh=0;G.forEach((g,i)=>{{if(t>=g){{n=i+1;sh+=Math.sin((t-g)*90)*4*Math.exp(-(t-g)*14)}}}});const z=R.e(t,G[2],.6);R.cam("{s}-c",1.02+.1*z,1130,560);R.set("{s}-cua",{{transform:`translate(${{sh}} 0)`}});R.set("{s}-red",{{opacity:.24*z}});R.set("{s}-g",{{opacity:R.flick(t)*(1-.4*z)}});R.face("{s}t",t,{{look:1,brow:-12}});const e=R.$("{s}-n");e.textContent=n||"";R.pop("{s}-n",t,n?G[n-1]:99);e.style.color=n>2?"#E8503A":"#F2C765"}});'''
    return svg,so(f'{s}-n',1420,460,'',340),js

@phim.canh('dan',tu='L04')           # cận mặt, người nói mấp máy theo giọng
def dan(c):
    s=c.id
    svg=defs(s)+bg(s)+glow(s,1500,220,760)+bust(s+'p','bay',620,480,3,s)+vg(s)
    js=f'''const k={c.talk('L04')};R.scene("{s}",D,t=>{{R.set("{s}-g",{{opacity:R.flick(t)*.75}});R.face("{s}p",t,{{talk:k,look:.7,brow:10}});R.card("{s}-1",t,{c.f('L04',.35)})}});'''
    return svg,the(f'{s}-1',1060,400,'Ba tiếng: đừng mở','do',54),js

@phim.canh('mo',tu='L05')            # cửa mở ra, bên ngoài tối đen
def mo(c):
    s=c.id
    svg=trong_nha(s)+person(s+'t','tam',860,960,1.25)+'</g>'+f'<rect id="{s}-den" width="1920" height="1080" fill="#030202" opacity="0"/>'+vg(s)
    js=f'''const M={c.ev('mo')};R.scene("{s}",D,t=>{{const k=R.e(t,M,.9);R.cam("{s}-c",1.04+.22*R.e(t,M,2.2),1130,560);R.set("{s}-cua",{{transform:`translate(${{-150*k}} 0) scale(${{1-.82*k}} 1)`}});R.set("{s}-g",{{opacity:R.flick(t)*(1-.5*k)}});R.face("{s}t",t,{{look:1,brow:-16}});R.set("{s}-den",{{opacity:R.e(t,D-.3,.27)}})}});'''
    return svg,'',js

phim.xuat()
