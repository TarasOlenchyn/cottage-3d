# одна сторінка для перегляду без інтернету
import base64,json,glob,os,re
s=open('src/index.html').read();b=lambda p:base64.b64encode(open(p,'rb').read()).decode()
I={os.path.basename(p)[:-4]:b(p) for p in glob.glob('site/img/*.jpg') if 'HERO' not in p}
def r(o,n):
    global s
    assert o in s,o;s=s.replace(o,n)
r('src="img/HERO.jpg"',f'src="data:image/jpeg;base64,{b("site/img/HERO.jpg")}"')
r('src="img/${i.f}.jpg"','src="${U(i.f)}"');r("'img/'+x.f+'.jpg'","U(x.f)")
r('href="img/arkush-${n}.jpg"','target="_blank" href="${U("arkush-"+n)}"');r('src="img/arkush-${n}-s.jpg"','src="${U("arkush-"+n+"-s")}"')
r('href="../"','href="https://tarasolenchyn.github.io/cottage-3d/"');r('href="kreslennia.pdf"','href="Креслення.pdf"');r('href="spetsyfikatsiia.xlsx"','href="Специфікація.xlsx"')
s=s.replace('href="cottage.glb"','href="Котедж.glb"')
r('<script src="data.js"></script>','<script>'+open('site/data.js').read().replace('</','<\\/')+'\nconst B_='+json.dumps(I)+',C_={};const U=n=>C_[n]||(C_[n]=URL.createObjectURL(new Blob([Uint8Array.from(atob(B_[n]),c=>c.charCodeAt())],{type:"image/jpeg"})));</script>')
r("await js('model.js');await js('viewer.js');","")
s=s.replace('</body>','') 
s+='\n<script>'+open('site/model.js').read()+'</script>\n<script>'+open('site/viewer.js').read().replace('</script','<\\/script')+'</script>\n'
open('/tmp/single.html','w').write(s);print(len(s.encode())/1e6,'MB')
