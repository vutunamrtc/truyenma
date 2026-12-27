import sys,os,json,subprocess
from pathlib import Path
# Bộ cài cho người mới đặt Python riêng ở ~/.ke-chuyen-ma/env. Có thì luôn dùng nó, dù lệnh được gọi bằng python nào.
_h=Path(os.environ.get('KCM_HOME') or Path.home()/'.ke-chuyen-ma')/'env';ENV_PY=_h/('Scripts/python.exe' if os.name=='nt' else 'bin/python')
if ENV_PY.exists() and Path(sys.prefix).resolve()!=_h.resolve() and not os.environ.get('_KCM'):
    sys.exit(subprocess.run([str(ENV_PY),*sys.argv],env={**os.environ,'PYTHONUTF8':'1'}).returncode)
sys.stdout.reconfigure(encoding='utf-8',errors='replace')
SKILL=Path(__file__).resolve().parent.parent
def project():
    if len(sys.argv)<2 or sys.argv[1].startswith('-'): sys.exit(f'Dùng: python {Path(sys.argv[0]).name} <thư mục dự án>')
    p=Path(sys.argv[1]).resolve()
    if not (p/'script/lines.json').exists(): sys.exit(f'Không thấy {p}/script/lines.json. Tạo dự án bằng new_project.py trước.')
    return p
def load(p):
    S=json.loads((p/'script/lines.json').read_text('utf-8'))
    ids=[l['id'] for l in S['lines']]
    if len(ids)!=len(set(ids)): sys.exit('lines.json có id trùng nhau.')
    return S
def up(rel,start=SKILL):
    """Tìm đường dẫn tương đối ở thư mục hiện tại, thư mục skill và mọi thư mục cha."""
    for base in (Path.cwd(),start):
        for d in (base,*base.parents):
            if (d/rel).exists(): return d/rel
