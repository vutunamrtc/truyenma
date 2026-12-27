"""python doctor.py          Kiểm tra máy đã đủ đồ chưa
python doctor.py --tai    Tải trước mô hình giọng đọc và mô hình nghe (khoảng 1,2 GB nếu chưa có)
python doctor.py --thu <thư mục>   Dựng thử trọn vẹn video mẫu 17 giây"""
import sys,os,shutil,subprocess,importlib.util as iu
from pathlib import Path
from common import up,SKILL,ENV_PY
HERE=Path(__file__).resolve().parent;bad=[]
def row(ok,name,fix=''):
    print(('  OK    ' if ok else '  THIẾU ')+name+('' if ok else f'  -> {fix}'),flush=True)
    if not ok: bad.append(name)
def ver(c):
    try:
        r=subprocess.run(c,capture_output=True,text=True,encoding='utf-8',errors='replace',timeout=120);return (r.stdout+r.stderr).strip() if r.returncode==0 else ''
    except Exception: return ''
if '--tai' in sys.argv:
    print('Mô hình giọng đọc...',flush=True)
    from vieneu import Vieneu
    Vieneu(backend='onnx',precision='fp32').infer('Xin chào.',voice='Đức Trí')
    print('Mô hình nghe...',flush=True)
    from faster_whisper import WhisperModel
    WhisperModel('small',device='cpu',compute_type='int8');sys.exit()
if '--thu' in sys.argv:
    i=sys.argv.index('--thu')+1
    if i>=len(sys.argv): sys.exit('Thiếu tên thư mục: --thu <thư mục>')
    p=Path(sys.argv[i]).resolve()
    steps=[('new_project.py',),('tts.py',),('check_voice.py',),('audio.py',),('build.py',),('render.py','xuat')]
    if (p/'script/lines.json').exists(): steps=steps[1:]
    for n,(s,*a) in enumerate(steps,1):
        print(f'\n[{n}/{len(steps)}] {s}',flush=True)
        if subprocess.run([sys.executable,str(HERE/s),str(p),*a]).returncode: sys.exit(f'Dừng ở {s}.')
    print('\nVIDEO THỬ:',p/f'renders/{p.name}.mp4');sys.exit()
print('Python:',sys.executable)
for t in ('ffmpeg','ffprobe'): row(bool(ver([t,'-version'])),t,'cài FFmpeg rồi mở lại ứng dụng')
v=ver(['node','-v']);row(v.startswith('v') and int(v[1:].split('.')[0])>=22,f'Node.js 22 trở lên ({v or "chưa có"})','https://nodejs.org')
cli=up('tools/node_modules/.bin/hyperframes.cmd' if os.name=='nt' else 'tools/node_modules/.bin/hyperframes')
if v:
    c=[str(cli)] if cli else [shutil.which('npx') or 'npx','--yes','hyperframes@0.10.62']
    row(bool(ver([*c,'--version'])),'HyperFrames','npx hyperframes@0.10.62 browser ensure')
for m,n in dict(numpy='numpy',scipy='scipy',soundfile='soundfile',PIL='pillow',cv2='opencv',faster_whisper='faster-whisper').items(): row(bool(iu.find_spec(m)),n,'chạy lại bộ cài')
alt=os.environ.get('VIENEU_PY') or up('voice-studio/VieNeu-TTS/.venv/Scripts/python.exe') or up('voice-studio/VieNeu-TTS/.venv/bin/python')
row(bool(iu.find_spec('vieneu') or alt),'VieNeu-TTS','chạy lại bộ cài, hoặc tự thu giọng')
hub=Path(os.environ.get('HF_HUB_CACHE') or Path(os.environ.get('HF_HOME') or Path.home()/'.cache/huggingface')/'hub')
for d,n in (('models--pnnbao-ump--VieNeu-TTS-v3-Turbo','mô hình giọng đọc'),('models--Systran--faster-whisper-small','mô hình nghe')): row((hub/d/'snapshots').exists(),n,'python doctor.py --tai')
print('\nĐủ đồ, dựng video được.' if not bad else f'\nCòn thiếu {len(bad)} mục.');sys.exit(1 if bad else 0)
