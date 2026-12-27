"""python render.py <dự án> soi [giây,giây,...]   Chụp khung hình thành một bảng ảnh (mặc định: mỗi cảnh 2 khung)
python render.py <dự án> xuat                   Kiểm tra, xuất MP4, chỉnh -14 LUFS, đo lại, chụp bảng ảnh từ bản xuất"""
import sys,json,subprocess,shutil,os,re,math
from pathlib import Path
from PIL import Image,ImageDraw
from common import project,up
P=project();mode=sys.argv[2] if len(sys.argv)>2 else 'soi';TL=json.loads((P/'script/timeline.json').read_text('utf-8'))
cli=up('tools/node_modules/.bin/hyperframes.cmd' if os.name=='nt' else 'tools/node_modules/.bin/hyperframes')
HF=[str(cli)] if cli else [shutil.which('npx') or 'npx','--yes','hyperframes@0.10.62']
def hf(*a):
    r=subprocess.run([*HF,*map(str,a)],capture_output=True,text=True,encoding='utf-8',errors='replace')
    return r.returncode,r.stdout+r.stderr
SC=json.loads((P/'script/scenes.json').read_text('utf-8'));OUT=P/'.soi'
def sheet(fr,name):
    c=4;w=480;S=Image.new('RGB',(c*w,-(-len(fr)//c)*270))
    for i,(t,im) in enumerate(fr):
        im=im.convert('RGB').resize((w,270));d=ImageDraw.Draw(im);d.rectangle((0,0,62,16),fill=0);d.text((4,2),f'{t:.2f}s',fill='yellow');S.paste(im,(i%c*w,i//c*270))
    f=OUT/name;S.save(f,quality=88);print('Bảng ảnh:',f)
def sheets(fr,name):
    for i in range(0,len(fr),24): sheet(fr[i:i+24],f'{name}-{i//24+1}.jpg')
ts=[float(x) for x in sys.argv[3].split(',')] if len(sys.argv)>3 else [round(a+(b-a)*f,2) for _,a,b in SC for f in(.35,.9)]
OUT.mkdir(exist_ok=True)
if mode=='soi':
    fr=[]
    for i in range(0,len(ts),24):
        d=OUT/'raw';shutil.rmtree(d,ignore_errors=True);part=ts[i:i+24]
        rc,o=hf('snapshot',P,'--at',','.join(map(str,part)),'--no-end','-o',d)
        g=sorted(x for x in d.glob('*.png') if 'sheet' not in x.name) if d.exists() else []
        if rc or len(g)!=len(part): sys.exit('Chụp lỗi:\n'+o[-2500:])
        fr+=[(t,Image.open(f).copy()) for t,f in zip(part,g)]
    sheets(fr,'soi')
else:
    rc,o=hf('check',P);o='\n'.join(l for l in o.split('\n') if 'font_face_local' not in l and 'Add a url() source' not in l)
    if rc: sys.exit('Kiểm tra KHÔNG đạt:\n'+o[-4000:])
    print('Kiểm tra đạt.');[print(' ',l.strip()) for l in o.split('\n') if '⚠' in l]
    raw=OUT/'raw.mp4';fin=P/f'renders/{P.name}.mp4';fin.parent.mkdir(exist_ok=True)
    rc,o=hf('render',P,'-o',raw,'-f','30','--quiet')
    if rc or not raw.exists(): sys.exit('Xuất lỗi:\n'+o[-3000:])
    subprocess.run(['ffmpeg','-v','error','-y','-i',str(raw),'-c:v','copy','-af','loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000','-c:a','aac','-b:a','192k','-movflags','+faststart',str(fin)],check=True);raw.unlink()
    e=subprocess.run(['ffmpeg','-hide_banner','-i',str(fin),'-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True,encoding='utf-8',errors='replace').stderr
    dur=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',str(fin)],capture_output=True,text=True).stdout)
    I=float(re.findall(r'I:\s+(-?[\d.]+) LUFS',e)[-1]);pk=re.findall(r'Peak:\s+(-?[\d.]+)',e)[-1]
    print(f"{fin}\nDài {dur:.1f}s (cần {TL['duration']:.1f}), {I} LUFS, đỉnh {pk} dBFS")
    if abs(dur-TL['duration'])>.4 or abs(I+14)>1: print('CẢNH BÁO: độ dài hoặc độ lớn lệch chuẩn.')
    import cv2;c=cv2.VideoCapture(str(fin));fr=[]
    for t in ts:
        c.set(1,int(t*30));ok,f=c.read()
        if ok: fr.append((t,Image.fromarray(f[:,:,::-1])))
    sheets(fr,'xuat')
