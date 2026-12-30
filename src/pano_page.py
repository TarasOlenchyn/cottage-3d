# сторінка огляду 360°: беру готові панорами з fin360/, пишу kotedzh/360/
import math,json,os,sys,shutil
from PIL import Image
H=os.path.dirname(os.path.abspath(__file__));exec(open(H+'/pano_rooms.py').read())
SRC,OUT=sys.argv[1],sys.argv[2];os.makedirs(OUT,exist_ok=True)
N={'vitalnia':('Вітальня',1,(4.6,2.6)),'kuhnia':('Кухня',1,(5.3,2.6)),'peredpokii':('Передпокій',1,(1.2,2.5)),'sanvuzol1':('Санвузол',1,(.4,1.35)),'podviria':('Двір',1,(2.4,8)),
'zal':('Спортзал',0,(4.2,1.0)),'maisternia':('Майстерня',0,(.3,4.0)),'pralnia':('Пральня',0,(.8,.2)),
'korydor2':('Коридор',2,(2.6,.3)),'sanvuzol2':('Санвузол',2,(.4,1.3)),'batky':('Спальня батьків',2,(.5,4.0)),'dity':('Дитяча',2,(5.2,3.2)),
'korydor3':('Коридор',3,(4.9,2.0)),'harderob':('Гардероб',3,(.8,.3)),'vidpochynok':('Кімната відпочинку',3,(.5,4.2))}
# перехід: звідки, куди, точка (x, глибина, z), стрілка, чи зберігати напрям погляду
L=[('kuhnia','vitalnia',(3.6,5.4,.7),'',1),('vitalnia','kuhnia',(3.0,3.2,.7),'',1),
('kuhnia','peredpokii',(1.1,4.2,.9),'',1),('peredpokii','kuhnia',(1.35,3.6,.9),'',1),
('vitalnia','peredpokii',(1.3,3.9,.9),'',0),
('peredpokii','podviria',(1.1,7.7,1.0),'',0),('podviria','peredpokii',(1.08,8.0,1.0),'',0),
('kuhnia','sanvuzol1',(1.75,1.6,1.0),'',1),('sanvuzol1','kuhnia',(1.75,1.6,1.0),'',1),
('kuhnia','korydor2',(2.75,.6,1.5),'↑',0),('korydor2','kuhnia',(5.0,1.2,Z2+.8),'↓',0),
('kuhnia','zal',(4.85,.9,1.0),'↓',0),('zal','kuhnia',(2.6,.6,ZB+1.1),'↑',0),
('zal','maisternia',(1.75,4.8,ZB+.7),'',1),('maisternia','zal',(2.6,3.6,ZB+.8),'',1),
('zal','pralnia',(1.1,2.6,ZB+1.0),'',1),('pralnia','zal',(1.1,2.6,ZB+1.0),'',1),
('maisternia','pralnia',(1.1,2.6,ZB+1.0),'',1),
('korydor2','sanvuzol2',(1.75,1.6,Z2+1.0),'',1),('sanvuzol2','korydor2',(1.75,1.6,Z2+1.0),'',1),
('korydor2','batky',(2.3,2.2,Z2+1.0),'',1),('batky','korydor2',(2.3,2.2,Z2+1.0),'',1),
('korydor2','dity',(3.65,2.2,Z2+1.0),'',1),('dity','korydor2',(3.65,2.2,Z2+1.0),'',1),
('korydor2','korydor3',(2.3,.6,Z2+1.3),'↑',0),('korydor3','korydor2',(5.0,1.2,Z3+.8),'↓',0),
('korydor3','harderob',(2.3,1.55,Z3+1.0),'',1),('harderob','korydor3',(2.3,1.55,Z3+1.0),'',1),
('korydor3','vidpochynok',(4.5,2.3,Z3+1.0),'',1),('vidpochynok','korydor3',(4.5,2.3,Z3+1.0),'',1)]
def ang(a,b):
    dx,dy,dz=b[0]-a[0],a[1]-b[1],b[2]-a[2];return max(-14,round(math.degrees(math.atan2(dz,math.hypot(dx,dy))),1)),round(math.degrees(math.atan2(dx,dy)),1)
def sun(im): # сонце з HDRI після знешумлення має темне кільце: замальовуємо білим
    from PIL import ImageDraw,ImageFilter
    w,h=im.size;c=(round((125+180)/360*w),round((90-11)/180*h));q=w//60;box=(c[0]-q,c[1]-q,c[0]+q,c[1]+q);t=im.crop(box);g=t.convert('L')
    P=[(x,y) for x in range(2*q) for y in range(2*q) if g.getpixel((x,y))<150]
    if not P:return im
    x0,x1,y0,y1=min(p[0] for p in P),max(p[0] for p in P),min(p[1] for p in P),max(p[1] for p in P);m=Image.new('L',t.size,0)
    print('сонце',x0,x1,y0,y1,'з',2*q);e=w//250
    ImageDraw.Draw(m).ellipse((x0-e,y0-e,x1+e,y1+e),fill=255);t.paste((255,255,255),(0,0),m.filter(ImageFilter.GaussianBlur(e/3)));im.paste(t,box);return im
ready=[k for k in N if os.path.exists(f'{SRC}/{k}.png')];D={}
F=['Підвал','1 поверх','2 поверх','Мансарда']
for k in ready:
    n,f,l=N[k];p=R[k]['p'];im=Image.open(f'{SRC}/{k}.png').convert('RGB');im=sun(im) if k=='podviria' else im;im.save(f'{OUT}/{k}.jpg',quality=86,progressive=True,optimize=True)
    D[k]=dict(name=n,floor=f,yaw=ang(p,(*l,p[2]))[1],pitch=8 if k=='podviria' else -8,hot=[[*ang(p,q),b,s,same] for a,b,q,s,same in L if a==k and b in ready])
t=open(H+'/pano.html',encoding='utf8').read().replace('/*ROOMS*/',json.dumps(D,ensure_ascii=False)).replace('/*FLOORS*/',json.dumps(F,ensure_ascii=False))
open(OUT+'/index.html','w',encoding='utf8').write(t)
os.makedirs(OUT+'/lib',exist_ok=True)
print(len(ready),'кімнат',{k:os.path.getsize(f'{OUT}/{k}.jpg')//1024 for k in ready})
