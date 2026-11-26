import base64, io, os, re
from PIL import Image
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
src = open(os.path.join(ROOT, 'index.html'), encoding='utf8').read()
s = open(os.path.join(ROOT, '1127', 'index.html'), encoding='utf8').read()
m = re.search(r"const SAMPLE_SRC = 'data:image/jpeg;base64,([A-Za-z0-9+/=]+)'", src)
old = Image.open(io.BytesIO(base64.b64decode(m.group(1)))).convert('RGB')
k = 600 / 1080
uris = []
for (wx, wy) in [(63, 77), (552, 77), (63, 789), (552, 789)]:
    box = tuple(int(round(v * k)) for v in (wx + 9, wy + 9, wx + 466 - 9, wy + 690 - 9))
    img = old.crop(box).resize((466, 690), Image.LANCZOS)
    b = io.BytesIO(); img.save(b, 'JPEG', quality=88)
    uris.append('data:image/jpeg;base64,' + base64.b64encode(b.getvalue()).decode())
t = s.replace('const state = {', 'window.__t = () => ({ state, THEMES, set: (i, d) => { theme = THEMES[i]; withDate = d; }, composeStrip, frameReady });\n  const state = {', 1)
t = t.replace('<style>', '<style>#gate{display:none!important}', 1)
tail = """<script>
(async()=>{ const B=window.__t(), U=%s;
 await B.frameReady; try{ await document.fonts.load("italic 700 20px 'BithumbGothicOriginal'"); }catch(e){}
 const imgs=await Promise.all(U.map(u=>new Promise(r=>{const i=new Image(); i.onload=()=>r(i); i.src=u;})));
 B.state.photos=imgs.map(i=>{const c=document.createElement('canvas'); c.width=i.width; c.height=i.height; c.getContext('2d').drawImage(i,0,0); return c;});
 document.body.innerHTML=''; document.body.style.cssText='margin:0;display:flex;background:#888';
 [[0,false],[1,true],[2,true],[3,false]].forEach(([i,d])=>{ B.set(i,d); const c=B.composeStrip(); c.style.cssText='width:270px;height:480px;display:block'; document.body.appendChild(c); });
})();
</script></body>""" % str(uris).replace("'", '"')
t = t.replace('</body>', tail)
open(os.path.join(ROOT, '1127', '_t.html'), 'w', encoding='utf8').write(t)
print('ok')
