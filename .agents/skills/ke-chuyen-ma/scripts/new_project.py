"""Tạo dự án mới: python new_project.py <thư mục> [--vi-du]   (--vi-du: chép nguyên tập mẫu Bảy đồng xu)"""
import shutil,sys
from pathlib import Path
from common import SKILL
if len(sys.argv)<2: sys.exit(__doc__)
p=Path(sys.argv[1]).resolve()
if (p/'script/lines.json').exists(): sys.exit(f'{p} đã có dự án, không ghi đè.')
for d in ('script','assets/voice','assets/audio','compositions','renders'): (p/d).mkdir(parents=True,exist_ok=True)
for f in ('rig.js','gsap.min.js'): shutil.copy(SKILL/'assets'/f,p/'assets')
src=SKILL/('examples/bay-dong-xu' if '--vi-du' in sys.argv else 'assets/khung')
shutil.copy(src/'script/lines.json',p/'script'); shutil.copy(src/'scenes.py',p)
print('Đã tạo',p)
