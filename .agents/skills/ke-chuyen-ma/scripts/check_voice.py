"""Cho Whisper nghe lại, chọn bản khớp lời nhất -> script/picks.json. Báo câu đáng ngờ."""
import json,re,difflib
from concurrent.futures import ThreadPoolExecutor
from common import project,load
try: import faster_whisper
except ImportError: raise SystemExit('Thiếu faster-whisper. Chạy bộ cài, hoặc bỏ qua bước này và tự nghe giọng trong assets/voice.')
from faster_whisper import WhisperModel
P=project();S=load(P);F=P/'script/picks.json'
try: m=WhisperModel('small',device='cpu',compute_type='int8',cpu_threads=3,num_workers=4,local_files_only=True)
except Exception: raise SystemExit('Chưa có mô hình Whisper small trên máy (khoảng 480 MB). Xin phép người dùng rồi tải: python -c "from faster_whisper import WhisperModel;WhisperModel(\'small\')"')
D=dict(zip('0 1 2 3 4 5 6 7 8 9'.split(),'không một hai ba bốn năm sáu bảy tám chín'.split()))
n=lambda s:[D.get(w,w) for w in re.findall(r'\w+',s.lower())]
cache=json.loads((P/'assets/voice/cache.json').read_text()) if (P/'assets/voice/cache.json').exists() else {}
old=json.loads(F.read_text()) if F.exists() else {}
def go(a):
    l,k=a;s,_=m.transcribe(str(P/f"assets/voice/{l['id']}_{k}.wav"),language='vi',beam_size=3);t=' '.join(x.text for x in s).strip()
    return l,k,round(difflib.SequenceMatcher(None,n(l['text']),n(t)).ratio(),2),t
todo=[(l,k) for l in S['lines'] if (P/f"assets/voice/{l['id']}_0.wav").exists() and old.get(l['id'],{}).get('h','?')!=cache.get(l['id']) for k in(0,1)]
with ThreadPoolExecutor(4) as ex: R=list(ex.map(go,todo))
best={}
for l,k,r,t in R:
    if l['id'] not in best or r>best[l['id']][1]: best[l['id']]=(k,r,t,l['text'])
for i,(k,r,t,g) in best.items():
    old[i]=dict(k=k,r=r,h=cache.get(i))
    if r<.65: print(f'NGHE LẠI {i} ({r}): "{g}"  máy nghe ra: "{t}"')
F.write_text(json.dumps(old));print(f'Đã kiểm {len(best)} câu.')
