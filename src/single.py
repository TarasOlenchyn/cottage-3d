# одна сторінка для перегляду без інтернету
import base64,json,glob,os,re
s=open('src/index.html').read();b=lambda p:base64.b64encode(open(p,'rb').read()).decode()
from PIL import Image;import io
def bj(p): # аркуші трохи сильніше стискаємо, щоб файл був до 25 МБ (ліміт копіювання на ноутбук)
    if 'arkush' not in p:return b(p)
    o=io.BytesIO();Image.open(p).save(o,'JPEG',quality=62,optimize=True,progressive=True);return base64.b64encode(o.getvalue()).decode()
I={os.path.basename(p)[:-4]:bj(p) for p in glob.glob('site/img/*.jpg') if 'HERO' not in p and 'video' not in p and '360' not in p}
def r(o,n):
    global s
    assert o in s,o;s=s.replace(o,n)
r('src="img/HERO.jpg"',f'src="data:image/jpeg;base64,{b("site/img/HERO.jpg")}"')
r('src="img/video.jpg"',f'src="data:image/jpeg;base64,{b("site/img/video.jpg")}"')
r('src="img/360.jpg"',f'src="data:image/jpeg;base64,{b("site/img/360.jpg")}"');r('href="360/"','target="_blank" href="https://tarasolenchyn.github.io/cottage-3d/kotedzh/360/"')
r('src="img/${i.f}.jpg"','src="${U(i.f)}"');r("'img/'+x.f+'.jpg'","U(x.f)")
r('href="img/arkush-${n}.jpg"','target="_blank" href="${U("arkush-"+n)}"');r('src="img/arkush-${n}-s.jpg"','src="${U("arkush-"+n+"-s")}"')
r('href="../"','href="https://tarasolenchyn.github.io/cottage-3d/"');r('href="kreslennia.pdf"','href="Креслення.pdf"');r('href="spetsyfikatsiia.xlsx"','href="Специфікація.xlsx"')
s=s.replace('href="cottage.glb"','href="Котедж.glb"')
r('<script src="data.js"></script>','<script>'+open('site/data.js').read().replace('</','<\\/')+'\nconst B_='+json.dumps(I)+',C_={};const U=n=>C_[n]||(C_[n]=URL.createObjectURL(new Blob([Uint8Array.from(atob(B_[n]),c=>c.charCodeAt())],{type:"image/jpeg"})));</script>')
r("await js('model.js');await js('viewer.js');","")
s=s.replace('spetsyfikatsiia.html','Специфікація.html')
h=open('site/spetsyfikatsiia.html').read()
for a_,b_ in(('href="./"','href="Сторінка без інтернету.html"'),('href="spetsyfikatsiia.xlsx"','href="Специфікація.xlsx"')):
    assert a_ in h;h=h.replace(a_,b_)
open('/tmp/spets.html','w').write(h)
s=s.replace('</body>','') 
s+='\n<script>'+open('site/model.js').read()+'</script>\n<script>'+open('site/viewer.js').read().replace('</script','<\\/script')+'</script>\n'
open('/tmp/single.html','w').write(s);print(len(s.encode())/1e6,'MB')
