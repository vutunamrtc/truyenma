"""Tạo giọng từng câu bằng VieNeu-TTS (máy cá nhân, không gửi đi đâu).
python tts.py <dự án> [--voices]   Chỉ tạo lại câu có lời, giọng hoặc nhiệt độ thay đổi.
Tự thu giọng: đặt file vào assets/voice/thu/<id>.wav, câu đó sẽ không dùng máy đọc."""
import sys,json,os,subprocess,hashlib
from common import project,load,up
try: from vieneu import Vieneu
except ImportError:
    py=os.environ.get('VIENEU_PY') or up('voice-studio/VieNeu-TTS/.venv/Scripts/python.exe') or up('voice-studio/VieNeu-TTS/.venv/bin/python')
    if not py or os.environ.get('_KCM'): sys.exit('Không thấy VieNeu-TTS. Đặt biến VIENEU_PY trỏ tới python của nó, hoặc tự thu giọng vào assets/voice/thu/.')
    sys.exit(subprocess.run([str(py),*sys.argv],env={**os.environ,'_KCM':'1','PYTHONUTF8':'1'}).returncode)
import numpy as np,soundfile as sf
P=project();S=load(P);V=P/'assets/voice';V.mkdir(parents=True,exist_ok=True)
t=Vieneu(backend='onnx',precision='fp32')
if '--voices' in sys.argv:
    for l,i in t.list_preset_voices(): print(l,'| id:',i)
    sys.exit()
C=V/'cache.json';cache=json.loads(C.read_text()) if C.exists() else {}
for L in S['lines']:
    v=L.get('voice',S.get('voice','Đức Trí'));T=L.get('temp',.8);say=L.get('say',L['text'])
    if (V/f"thu/{L['id']}.wav").exists(): print(L['id'],'dùng bản tự thu');continue
    h=hashlib.md5(f'{say}|{v}|{T}'.encode()).hexdigest()
    if cache.get(L['id'])==h and all((V/f"{L['id']}_{k}.wav").exists() for k in(0,1)): continue
    for k in(0,1):
        w=np.asarray(t.infer(say,voice=v,temperature=T,silence_p=.3),dtype=np.float32)
        i=np.where(abs(w)>.006)[0]
        if not len(i): sys.exit(f"{L['id']}: giọng rỗng, thử đổi câu.")
        w=w[max(0,i[0]-1400):i[-1]+2400].copy();n=min(480,len(w)//4);w[:n]*=np.linspace(0,1,n);w[-3*n:]*=np.linspace(1,0,3*n)
        sf.write(V/f"{L['id']}_{k}.wav",w,48000)
    cache[L['id']]=h;C.write_text(json.dumps(cache));print(L['id'],round(len(w)/48000,2),'s',flush=True)
