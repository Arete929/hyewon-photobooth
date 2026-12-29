# 파일명: make_grad.py | @version 1.0.0 — 졸업식 프레임 4종을 «날짜 없이» 다시 뽑는다(날짜는 앱이 찍는 날 날짜로 그린다)
# 쓰는 법: python -X utf8 frame_src/make_grad.py <코덱스 재현자료 build_graduation_frames.py 경로>   → frames/grad1~4.png
import sys, shutil
from pathlib import Path
src = Path(sys.argv[1]).read_text(encoding="utf-8")
src = src.replace("import fitz\n", "").replace('PRINT_DATE = "2026. 12. 28."', 'PRINT_DATE = ""')
src = src.replace('OUT = Path("outputs/제55회-졸업식")', 'OUT = Path("frame_src/_grad_tmp")').replace("OUT.mkdir(exist_ok=True)", "OUT.mkdir(parents=True, exist_ok=True)")
src = src[:src.rindex("make_print_pdf([")]
ns = {}
exec(src, ns)
for i, d in enumerate(ns["DESIGNS"]):
    ns["build_frame"](i, d)
    shutil.copyfile(Path("frame_src/_grad_tmp") / f"{d[0]}-CP1500.png", f"frames/grad{i+1}.png")
    print(f"frames/grad{i+1}.png", d[1])
shutil.rmtree("frame_src/_grad_tmp")
