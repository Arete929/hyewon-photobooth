import base64, io, os, re, sys
from PIL import Image

ROOT = r'C:\Users\혜원여중\OneDrive - 혜원여자중학교\!!@Claud CODE_작업폴더\hyewon-photobooth-pages'
SP = r'C:\Users\혜원여중\AppData\Local\Temp\claude\33e479099a59cd05\2df2c795-7a7f-4804-bf36-406949da4f0a'
src = open(ROOT + r'\index.html', encoding='utf8').read()

def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:70])
    return s.replace(a, b)

frame_b64 = base64.b64encode(open(ROOT + r'\frame_src\frame_1127.png', 'rb').read()).decode()

s = src
s = re.sub(r"const FRAME_SRC = 'data:image/png;base64,[A-Za-z0-9+/=]+';", "const FRAME_SRC = 'data:image/png;base64,%s';" % frame_b64, s, count=1)
s = rep(s, 'src="vendor/peerjs.min.js"', 'src="../vendor/peerjs.min.js"')
s = rep(s, 'src="vendor/qrcode.js"', 'src="../vendor/qrcode.js"')
s = rep(s, "g.fillStyle = '#e6eefa'; g.fillRect(0, 0, SW, SH);", "g.fillStyle = '#ffeacb'; g.fillRect(0, 0, SW, SH);")
s = rep(s, "g.fillStyle = 'rgb(160,186,222)';", "g.fillStyle = 'rgb(205,150,106)';")
s = re.sub(r"APP_VER = 'v[0-9.]+'", "APP_VER = 'v1.8.0'", s, count=1)
s = re.sub(r'<em class="ver">v[0-9.]+', '<em class="ver">v1.8.0', s, count=1)
s = re.sub(r'@version [0-9.]+', '@version 1.8.0', s, count=1)
s = re.sub(r"파일명: index\.html", "파일명: 1127/index.html", s, count=1)
os.makedirs(ROOT + r'\1127', exist_ok=True)
open(ROOT + r'\1127\index.html', 'w', encoding='utf8').write(s)
open(ROOT + r'\1127\schedule.json', 'w', encoding='utf8').write(
    '{\n  "설명": "촬영이 열리는 시간(한국시간). 날짜는 YYYY-MM-DD, 시간은 24시간제 HH:MM. 줄을 추가하면 여러 번 열 수 있다.",\n  "open": [\n    { "date": "2026-11-26", "from": "00:00", "to": "23:59" },\n    { "date": "2026-11-27", "from": "00:00", "to": "23:59" }\n  ]\n}\n')

# 샘플 합성용 시험 페이지 (캐릭터 그림 4장)
# 앱에 이미 들어 있는 샘플(캐릭터 그림)에서 4칸을 잘라 쓴다 — 원본 파일이 임시 폴더에서 사라졌다
m = re.search(r"const SAMPLE_SRC = 'data:image/jpeg;base64,([A-Za-z0-9+/=]+)'", src)
old = Image.open(io.BytesIO(base64.b64decode(m.group(1)))).convert('RGB')   # 600 x 1067 (옛 프레임 포함)
k = 600 / 1080
uris = []
for (wx, wy) in [(63, 77), (552, 77), (63, 789), (552, 789)]:
    box = tuple(int(round(v * k)) for v in (wx + 9, wy + 9, wx + 466 - 9, wy + 690 - 9))
    img = old.crop(box).resize((466, 690), Image.LANCZOS)
    b = io.BytesIO(); img.save(b, 'JPEG', quality=90)
    uris.append('data:image/jpeg;base64,' + base64.b64encode(b.getvalue()).decode())
t = s.replace('window.__booth = { state };', 'window.__booth = { state, composeStrip, frameReady };')
t = t.replace('<style>', '<style>#gate{display:none!important}', 1)
tail = """<script>
(async()=>{ const B=window.__booth, U=%s;
 await B.frameReady; try{ await document.fonts.load("italic 700 20px 'BithumbGothicOriginal'"); }catch(e){}
 const imgs=await Promise.all(U.map(u=>new Promise(r=>{const i=new Image(); i.onload=()=>r(i); i.src=u;})));
 B.state.photos=imgs.map(i=>{const c=document.createElement('canvas'); c.width=i.width; c.height=i.height; c.getContext('2d').drawImage(i,0,0); return c;});
 const c=B.composeStrip(); document.body.innerHTML=''; document.body.style.margin=0;
 c.style.cssText='width:540px;height:960px;display:block'; document.body.appendChild(c);
})();
</script></body>""" % str(uris).replace("'", '"')
t = t.replace('</body>', tail)
open(SP + r'\scratchpad\t1127.html', 'w', encoding='utf8').write(t)
print('done')
