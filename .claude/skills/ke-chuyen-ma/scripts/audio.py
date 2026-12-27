"""Ghép giọng, tạo nền và hiệu ứng. Xuất assets/audio/{voice,bed,sfx}.wav và script/timeline.json (mốc cho phần hình).
Cách ghi hiệu ứng: xem references/am-thanh.md"""
import json,subprocess,sys,numpy as np,soundfile as sf
from scipy.signal import butter,sosfiltfilt
from common import project,load
SR=48000;P=project();S=load(P);L=S['lines'];rng=np.random.default_rng(S.get('seed',23));TEMPO=S.get('tempo',1.08);V=P/'assets/voice'
F=P/'script/picks.json';picks=json.loads(F.read_text()) if F.exists() else {}
bp=lambda x,a,b:sosfiltfilt(butter(2,[a,b],'band',fs=SR,output='sos'),x)
lp=lambda x,a:sosfiltfilt(butter(2,a,'low',fs=SR,output='sos'),x)
# --- giọng
clips=[];tot=.35
for l in L:
    own=V/f"thu/{l['id']}.wav";f=own if own.exists() else V/f"{l['id']}_{picks.get(l['id'],{}).get('k',0)}.wav"
    if not f.exists(): sys.exit(f"Thiếu giọng {l['id']}. Chạy tts.py trước.")
    o=V/f"{l['id']}.wav";af=('' if own.exists() else f'atempo={TEMPO},')+'highpass=f=60'
    subprocess.run(['ffmpeg','-v','error','-y','-i',str(f),'-af',af,'-ar',str(SR),'-ac','1',str(o)],check=True)
    w,_=sf.read(o);w=w*(.17*l.get('gain',1)/np.sqrt((w[abs(w)>.02]**2).mean()));clips.append(w);tot+=len(w)/SR
tail=S.get('tail',1.2);pa=[l.get('pause',.6) for l in L];k=1.
if S.get('duration'):
    k=(S['duration']-tail-tot)/sum(pa[:-1])
    if not .5<=k<=2: sys.exit(f"Không vừa {S['duration']}s: riêng phần đọc {tot:.1f}s, khoảng nghỉ phải nhân {k:.2f}. Thêm/bớt câu hoặc đổi duration.")
t=.35;T={};out=[]
for l,w,q in zip(L,clips,pa):
    d=len(w)/SR;e=[int(np.sqrt((w[int(i*SR/12):int((i+1)*SR/12)]**2).mean())>.05) for i in range(int(d*12))]
    o=dict(id=l['id'],text=l.get('caption',l['text']),start=round(t,3),end=round(t+d,3),env=e);T[l['id']]=o;out.append(o);t+=d+q*k
D=float(S.get('duration') or round(out[-1]['end']+tail,2));N=int(D*SR);voice=np.zeros(N)
for o,w in zip(out,clips): i=int(o['start']*SR);voice[i:i+len(w)]+=w[:N-i]
def when(i,at):
    if i not in T: sys.exit(f'Không có câu {i}')
    o=T[i]
    if isinstance(at,str): return (o['end'] if at[0]=='+' else o['start'])+float(at)
    return o['start']+at*(o['end']-o['start'])
# --- nền: một vòng 64s khép kín rồi lặp, nên tập dài vẫn nhẹ
W=64;n=W*SR;x=np.arange(n)/SR;q=lambda f:round(f*W)/W
def noise(a,b):
    f=np.fft.rfftfreq(n,1/SR);y=np.fft.irfft(np.fft.rfft(rng.standard_normal(n))*np.sqrt(1/(1+(f/b)**4))*np.sqrt((f/max(a,1))**4/(1+(f/max(a,1))**4) if a else 1),n);return y/y.std()
sin=lambda f:np.sin(2*np.pi*q(f)*x)
drone=sum(a*np.sin(2*np.pi*q(f)*x+2*sin(r)) for f,a,r in((61,.5,.05),(101,.35,.07),(130.8,.3,.043),(196,.12,.06),(265,.14,.09)))*(.75+.25*sin(1/9))*.011+noise(0,220)*.003
def chirp(f,per,cs,w):
    per=W/round(W/per);u=x%per;return sin(f)*sum(np.exp(-((u-c)/w)**2) for c in cs)*.0045
AMB=dict(night=lambda:chirp(5300,.42,(.03,.07,.11),.012)*(.6+.4*sin(1/7)),day=lambda:chirp(4050,.55,(.03,.09),.014),
 water=lambda:noise(350,1500)*(.35+.65*sin(1/7.4)**4)*.004,rain=lambda:noise(500,9000)*.012,wind=lambda:noise(180,700)*(.3+.7*sin(1/11)**2)*.007)
tile=lambda y:np.resize(y,N)
def gate(a,b,f=.5):
    g=np.zeros(N);i,j=max(0,int(a*SR)),min(N,int(b*SR));g[i:j]=1;m=int(f*SR);c=np.cumsum(np.insert(g,0,0));lo=np.clip(np.arange(N)-m//2,0,N);hi=np.clip(np.arange(N)+m//2,0,N);return (c[hi]-c[lo])/m
bed=tile(drone);made={}
for a in S.get('ambience',[{'type':'night'}]):
    if a['type'] not in AMB: sys.exit(f"Nền '{a['type']}' không có. Chọn: {', '.join(AMB)}")
    y=made.setdefault(a['type'],None)
    if y is None: y=made[a['type']]=AMB[a['type']]()
    s0=T[a['from']]['start']-.15 if 'from' in a else -1;s1=T[a['to']]['end']+.4 if 'to' in a else D+1
    bed+=tile(y)*gate(s0,s1)*a.get('gain',1)
for a in S.get('quiet',[]): bed*=1-.7*gate(T[a['from']]['start']-.2,T[a['to']]['end']+.2)
g0=5.
while g0<D-6:   # tiếng rít xa, rải theo hạt giống cố định
    d=rng.uniform(4,5.5);m=int(d*SR);u=np.arange(m)/m;f0=rng.uniform(480,620);f=f0+rng.uniform(200,450)*np.sin(np.pi*u);i=int(g0*SR);bed[i:i+m]+=(np.sin(2*np.pi*np.cumsum(f)/SR)*np.sin(np.pi*u)**2*.006)[:N-i];g0+=rng.uniform(11,18)
# --- hiệu ứng
U=lambda d:np.arange(int(d*SR))/SR
wn=lambda u:rng.standard_normal(len(u))
def boom():
    u=U(2.2);f=32+68*np.exp(-u/.33);return (np.tanh(np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-u/.75)*1.8)+.25*lp(wn(u),400)*np.exp(-u/.12))*np.minimum(1,u/.008)*.42
def coin():
    u=U(.9);j=rng.uniform(.97,1.03);y=sum(a*np.sin(2*np.pi*f*j*u+p)*np.exp(-u/d) for f,a,d,p in((2130,.5,.16,0),(3410,.8,.22,1),(5270,.6,.15,2),(7820,.3,.09,3),(480,.5,.05,0)))
    for dt,g in((.11,.35),(.18,.18)): m=int(dt*SR);y[m:]+=y[:-m]*g
    return y*np.minimum(1,u/.0008)*.08
def thump(f=58,v=.22):
    u=U(.35);return np.sin(2*np.pi*(f*u+.5*(1-np.exp(-u/.02))))*np.exp(-u/.13)*np.minimum(1,u/.005)*v
def heart(): y=np.zeros(int(.75*SR));a=thump();b=thump(50,.15);y[:len(a)]+=a;m=int(.33*SR);y[m:m+len(b)]+=b;return y
def knock(): u=U(.3);return (bp(wn(u),250,1400)*np.exp(-u/.018)*.35+np.sin(2*np.pi*170*u)*np.exp(-u/.05)*.22)*np.minimum(1,u/.001)
def scrape(): u=U(.6);return bp(wn(u),800,5500)*np.sin(np.pi*u/.6)**.5*(.6+.4*np.sin(2*np.pi*23*u))*.05+np.sin(2*np.pi*(240*u+50*u*u))*np.sin(np.pi*u/.6)*.02
def breath(): u=U(1.8);return bp(wn(u),600,4300)*np.sin(np.pi*u/1.8)**2*.06
def splash(): u=U(.9);return bp(wn(u),300,2600)*np.exp(-u/.25)*np.minimum(1,u/.06)*.06
def drip(): u=U(.3);return np.sin(2*np.pi*(900*u+900*u*u))*np.exp(-u/.05)*.06
def creak(): u=U(.9);f=95+45*np.sin(np.pi*u/.9)+8*np.sin(2*np.pi*3.1*u);p=np.cumsum(f)/SR;return bp((p%1<.12).astype(float)-.12,350,2400)*np.sin(np.pi*u/.9)*.16
def gust(): u=U(3.);return bp(wn(u),200,900)*np.sin(np.pi*u/3)**2*.07
FX=dict(boom=boom,coin=coin,thump=lambda:thump(62,.3),heartbeat=heart,knock=knock,scrape=scrape,breath=breath,splash=splash,drip=drip,creak=creak,wind=gust)
fx=np.zeros(N);ev={}
for l in L:
    for s in l.get('sfx',[]):
        if s['type'] not in FX and s['type']!='mark': sys.exit(f"{l['id']}: hiệu ứng '{s['type']}' không có. Chọn: {', '.join(FX)}, mark")
        at=s.get('at',0);ts=[when(l['id'],a) for a in (at if isinstance(at,list) else [at])]
        if 'repeat' in s: ts=[ts[0]+i*s.get('every',1.04) for i in range(s['repeat'])]
        if 'until' in s:
            z=when(s['until'][0],s['until'][1]);e=s.get('every',1.04);ts=list(np.arange(ts[0],z,e))
        ts=[round(float(v),3) for v in ts]
        if s.get('name'):
            if s['name'] in ev: sys.exit(f"Tên mốc '{s['name']}' bị trùng.")
            ev[s['name']]=ts if len(ts)>1 or isinstance(at,list) else ts[0]
        if s['type']=='mark': continue
        for v in ts:
            i=int(v*SR);y=FX[s['type']]()*s.get('gain',1)
            if 0<=i<N: y=y[:N-i];fx[i:i+len(y)]+=y
e=min(SR//2,N//4);bed[:e]*=np.linspace(0,1,e);bed[-e:]*=np.linspace(1,0,e)
lim=lambda y,c:np.where(abs(y)>c*.7,np.sign(y)*(c*.7+c*.3*np.tanh((abs(y)-c*.7)/(c*.3))),y)
G=1.58;A=dict(voice=lim(voice*G,.64),sfx=lim(fx*G,.27),bed=bed*G*1.5*S.get('bed_gain',1));(P/'assets/audio').mkdir(parents=True,exist_ok=True)
for nme,y in A.items(): sf.write(P/f'assets/audio/{nme}.wav',y,SR,subtype='PCM_16')
json.dump(dict(duration=D,lines=out,ev=ev),open(P/'script/timeline.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
db=lambda y:20*np.log10(np.sqrt((y**2).mean())+1e-9)
print(f"Dài {D:.1f}s, khoảng nghỉ x{k:.2f}. Giọng {db(A['voice'][abs(A['voice'])>.02]):.0f} dB, nền {db(A['bed']):.0f} dB, đỉnh tổng {abs(sum(A.values())).max():.2f}")
for o in out: print(o['id'],o['start'],o['end'],o['text'][:50])
print('Mốc hình:',ev)
