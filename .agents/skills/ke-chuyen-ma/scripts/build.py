"""Dựng hình: chạy scenes.py của dự án. python build.py <dự án>"""
import runpy,sys
from common import project
p=project();sys.dont_write_bytecode=True
runpy.run_path(str(p/"scenes.py"),run_name="__main__")
