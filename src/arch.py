from lib import *
# ---------- materials
WALL=noisebump(mat('Фарба біла тепла',(.86,.845,.81),.85),180,.06)
CEIL=mat('Стеля біла',(.9,.9,.885),.9)
ACC=noisebump(mat('Акцентна фарба (димчаста сіро-синя)',(.185,.215,.24),.88),60,.06)
SAGE=noisebump(mat('Акцентна фарба (приглушена оливкова)',(.235,.26,.21),.88),60,.06)
HERR=mat('Barlinek Dąb Tano ялинка 14x110x660',r=.42,tex='herr.png',tile=1.32,rot=45,bump=.12,tint=(.80,.77,.74))
PLANK=mat('Barlinek Dąb 1-lamel 14x180x725',r=.42,tex='plank.png',tile=(1.45,1.44),rot=90,bump=.12,tint=(.80,.77,.74))
OAK=mat('Дуб натуральний',r=.45,tex='oak.png',tile=1.1,bump=.1,tint=(.66,.60,.56))
OAKH=mat('Дуб (волокно горизонтально)',r=.45,tex='oak.png',tile=1.1,rot=90,bump=.1,tint=(.66,.60,.56))
WAL=mat('Темний дуб',r=.45,tex='walnut.png',tile=1.1,bump=.1)
TILEF=mat('Керамограніт з фото власника, 60x60 (формат оцінено)',r=.42,tex='tile_foto.jpg',tile=3.6,bump=.03)
LAM=mat('Ламінат Quick-Step Impressive IM1854, 1380x190x8',r=.5,tex='lam.png',tile=(1.52,2.76),bump=.05)
LST=mat('Ламінат IM1854 на сходах (волокно вздовж ширини маршу)',r=.5,tex='lam_step.png',tile=1.3,bump=.05)
LST2=mat('Ламінат IM1854 на сходах (поворот)',r=.5,tex='lam_step.png',tile=1.3,rot=90,bump=.05)
RIBM=mat('Argenta Marlen Slat Aspen 40x120, рельєф',r=.55,tex='slat_aspen.png',tile=1.2,bump=.05)
SLATW=mat('Рейки: шпон темного дуба, як фасади кухні',r=.42,tex='walnut.png',tile=1.1,bump=.08,tint=(1.0,.84,.74))
def slatemat():
    M=mat('Slate-Lite Silver Grey, сланець 1,5 мм',r=.62,tex='slate.png',tile=2.44);nt=M.node_tree;p=nt.nodes['Principled BSDF'];p.inputs['Specular IOR Level'].default_value=.55
    t=nt.nodes.new('ShaderNodeTexImage');t.image=bpy.data.images.load(T+'slate_h.png');t.image.colorspace_settings.name='Non-Color'
    b=nt.nodes.new('ShaderNodeBump');b.inputs['Strength'].default_value=1;b.inputs['Distance'].default_value=.006;nt.links.new(t.outputs[0],b.inputs['Height']);nt.links.new(b.outputs[0],p.inputs['Normal']);return M
SLATE=slatemat()
TILE=mat('Cerrad Identity Pearl 60x120',r=.35,tex='tile_grey.png',tile=(.6,1.2),bump=.08)
TILEB=mat('Керамограніт бежевий 60x120',r=.38,tex='tile_beige.png',tile=(.6,1.2),bump=.08)
BLACK=mat('Чорний матовий метал',(.018,.018,.02),.42,.6)
BLKP=mat('Чорний пластик',(.02,.02,.022),.35)
WHITE=mat('Білий лак',(.84,.84,.83),.32)
PVC=mat('Білий ПВХ',(.85,.85,.85),.3)
CHR=mat('Нержавіюча сталь',(.62,.62,.61),.25,1)
MIR=mat('Дзеркало',(.92,.93,.93),.02,1)
CER=mat('Кераміка біла',(.9,.9,.89),.08,coat=.6)
CONC=mat('Бетон',r=.8,tex='conc.png',tile=2,bump=.2)
FAC=noisebump(mat('Фасад світло-сірий',(.40,.395,.375),.92),250,.3)
FACW=noisebump(mat('Фасад білий',(.74,.72,.67),.92),250,.3)
DARK=mat('Темна покрівля',(.022,.024,.028),.5,.3)
PLIN=noisebump(mat('Цоколь темно-сірий',(.11,.112,.115),.85),40,.4)
GRASS=noisebump(mat('Газон',(.16,.22,.085),.95),300,1,.02)
PAVE=mat('Бруківка',r=.8,tex='tile_grey.png',tile=(.2,.1),tint=(.55,.55,.55))
RUB=noisebump(mat('Гумове покриття',(.028,.029,.031),.85),500,.5)
def glassmat():
    M=mat('Скло віконне',(1,1,1),0);nt=M.node_tree;nt.nodes.clear();N=nt.nodes.new
    o=N('ShaderNodeOutputMaterial');mx=N('ShaderNodeMixShader');t=N('ShaderNodeBsdfTransparent');g=N('ShaderNodeBsdfGlossy');f=N('ShaderNodeFresnel');lp=N('ShaderNodeLightPath');mt=N('ShaderNodeMath')
    t.inputs[0].default_value=(.93,.96,.95,1);g.inputs['Roughness'].default_value=.0;f.inputs[0].default_value=1.45
    mt.operation='MULTIPLY';L=nt.links.new;L(f.outputs[0],mt.inputs[0])
    iv=N('ShaderNodeMath');iv.operation='SUBTRACT';iv.inputs[0].default_value=1;L(lp.outputs['Is Shadow Ray'],iv.inputs[1]);ge=N('ShaderNodeNewGeometry');b2=N('ShaderNodeMath');b2.operation='SUBTRACT';L(iv.outputs[0],b2.inputs[0]);L(ge.outputs['Backfacing'],b2.inputs[1]);b2.use_clamp=True;L(b2.outputs[0],mt.inputs[1])
    L(mt.outputs[0],mx.inputs[0]);L(t.outputs[0],mx.inputs[1]);L(g.outputs[0],mx.inputs[2]);L(mx.outputs[0],o.inputs[0]);return M
GLASS=glassmat()
FRK=mat('Кухонні фасади: шпон темного дуба, вертикальна текстура',r=.42,tex='walnut.png',tile=1.1,bump=.08,tint=(1.0,.84,.74))
def LEDM(k=3000,s=14):return mat(f'LED {k}K {s}',cct(k),.5,emit=s)
root=bpy.context.scene.collection
C={k:col(k) for k in('Підвал','1 поверх','2 поверх','Мансарда','Фасад і ділянка','Сусідні секції (умовно)')}
CE={k:col(k+' · стеля') for k in('Підвал','1 поверх','2 поверх','Мансарда')}
def use(k,ce=False):COL[0]=(CE if ce else C)[k];NAME[:]=['']
ZB,Z1,Z2,Z3=-2.25,0.,3.05,6.10
W=5.57;XO0,XO1=-.25,5.82 # outer faces of party walls
def window(n,x0,x1,dw,z0,z1,splits,f=.07,door=None):
    """frame plane centre dw; splits: relative sash boundaries"""
    with at(n,0,0):
        e=.035
        for a in((x0,x0+f),(x1-f,x1)):box('рама',*a,dw-e,dw+e,z0,z1,PVC,.004)
        for a in((z0,z0+f),(z1-f,z1)):box('рама',x0+f,x1-f,dw-e,dw+e,*a,PVC,.004)
        xs=[x0]+[x0+(x1-x0)*s for s in splits]+[x1]
        for s in xs[1:-1]:box('імпост',s-.045,s+.045,dw-e,dw+e,z0+f,z1-f,PVC,.004)
        if splits:
            for s in xs[1:-1]:
                zz=min(max(z0+.35,(z0+z1)/2),z0+1.05);box('ручка HOPPE Atlanta з замком',s-.036,s-.006,dw-e-.012,dw-e,zz-.035,zz+.035,WHITE,.003);box('ручка',s-.028,s-.012,dw-e-.045,dw-e-.03,zz-.10,zz+.012,WHITE,.004);cyl('шийка',s-.02,zz,dw-e-.04,dw-e-.01,.008,WHITE,axis='d',seg=12)
        for a,b in zip(xs,xs[1:]):box('склопакет',a+f*.6,b-f*.6,dw-.012,dw+.012,z0+f*.6,z1-f*.6,GLASS)
def skirt(pts,z,h=.07,t=.014,M=None):
    for (a,b,c,d) in pts:box('плінтус',a,b,c,d,z,z+h,M or WHITE,.002)
def door(n,x,d,z,rot,w=.8,h=2.05,opened=0,M=None,wt=.13,hinge='l',glass=False):
    """opening centred at x, wall centre d; local y axis through wall"""
    M=M or WHITE
    with at(n,x,d,z,rot):
        for a in((-w/2-.0,-w/2+.03),(w/2-.03,w/2)):box('коробка',*a,-wt/2-.004,wt/2+.004,0,h,M if not glass else BLACK)
        box('коробка',-w/2,w/2,-wt/2-.004,wt/2+.004,h-.03,h,M if not glass else BLACK)
        s=1 if hinge=='l' else -1
        with at(n,s*(-w/2+.03),-wt/2+.022+.0,0,-opened*s):
            lw=w-.066
            a,b=(0,lw) if s==1 else (-lw,0)
            if glass:
                for q in((a,a+.045),(b-.045,b)):box('профіль',*q,-.018,.018,.008,h-.035,BLACK,.002)
                for q in((.008,.055),(1.0,1.03),(h-.08,h-.035)):box('профіль',a,b,-.016,.016,*q,BLACK,.002)
                box('скло',a+.02,b-.02,-.004,.004,.02,h-.05,GLASS)
            else:box('полотно',a,b,-.02,.02,.008,h-.035,M,.002)
            hx=b-.06 if s==1 else a+.06
            for sd in(-1,1):
                box('Comit Novelty розетка',hx-.026,hx+.026,sd*.02-.004,sd*.02+.004,1.0-.026,1.0+.026,BLACK,.003)
                cyl('шийка',hx,1.0,sd*.022,sd*.065,.009,BLACK,axis='d',seg=16)
                box('Comit Novelty ручка',min(hx,hx-s*.13),max(hx,hx-s*.13),sd*.065-.006,sd*.065+.006,.99,1.012,BLACK,.004)
# ---------- party walls + back wall per level (separate for cutaways)
LV=[('Підвал',ZB,Z1-.25,2.0),('1 поверх',Z1,Z2-.25,0),('2 поверх',Z2,Z3-.25,0),('Мансарда',Z3,8.70,0)]
for k,a,b,_ in LV:
    use(k);z1=b+.25 if k!='Мансарда' else 8.75
    top=z1
    NAME[:]=['Стіна']
    M=WALL
    box('ліва',XO0,0,-.25,7.95 if k=='Мансарда' else (7.27 if k!='Підвал' else 7.27),a,top,M);box('права',W,XO1,-.25,7.92,a,top,M)
    box('тильна',0,W,-.25,0,a,top,M)
# ---------- facade walls
def facade(k,z0,z1,lo,ro,plinth=False):
    NAME[:]=['Фасадна стіна'];O,I=(FACW,WALL) if not plinth else (PLIN,WALL)
    wallx('ліва (внутр.)',0,3.0,6.87,7.0,z0,z1,I,lo);wallx('ліва (зовн.)',0,2.6,7.0,7.27,z0,z1+.25,O,[(a,b,c,d) for a,b,c,d in lo])
    F=FAC if not plinth else PLIN
    box('уступ внутр.',2.87,3.0,7.0,7.49,z0,z1,I);t2=z1+(.0 if k=='2' else .25);box('уступ зовн.',2.6,2.87,7.0,7.92,z0,t2,F)
    wallx('права (внутр.)',2.87,W,7.49,7.62,z0,z1,I,ro);wallx('права (зовн.)',2.87,W,7.62,7.92,z0,t2,F,ro)
use('1 поверх');facade('1',0,2.8,[(.55,1.55,0,2.15)],[(3.26,5.41,.12,2.30)])
window('Вікно 1 пов. (наявне, ПВХ)',3.26,5.41,7.70,.12,2.30,[.38])
use('2 поверх');facade('2',Z2,Z2+2.8,[(.25,2.35,Z2+.10,Z2+2.42)],[(3.24,5.40,Z2+.35,Z2+2.40)])
window('Вікно 2 пов. (наявне, ПВХ)',3.24,5.40,7.70,Z2+.35,Z2+2.40,[.40])
window('Балконний блок (наявний, ПВХ)',.25,2.35,7.10,Z2+.10,Z2+2.42,[.31,.62])
box('стулка дверей',1.56,2.28,7.065,7.075,Z2+2.02,Z2+2.10,PVC)
use('Мансарда');NAME[:]=['Фасадна стіна']
mw=[(.52,2.27,Z3+.80,Z3+1.75),(3.53,5.28,Z3+.80,Z3+1.75)]
wallx('внутр.',0,W,7.53,7.66,Z3,Z3+2.6,WALL,mw);wallx('зовн.',0,W,7.66,7.92,Z3-.25,Z3+2.6,FAC,mw)
for a in mw:window('Вікно мансарди (наявне, ПВХ)',a[0],a[1],7.75,a[2],a[3],[.5]);box('підвіконня',a[0]-.03,a[1]+.03,7.45,7.72,a[2]-.03,a[2],WHITE,.005)
use('2 поверх');box('підвіконня',3.2,5.44,7.38,7.67,Z2+.32,Z2+.35,WHITE,.005)
use('Підвал');facade('п',ZB,-.25,[(.68,1.70,ZB,ZB+1.90)],[(3.6,4.6,-1.02,-.50)],True)
window('Вікно підвалу (наявне)',3.6,4.6,7.72,-1.02,-.50,[])
door('Двері підвалу зовнішні (утеплені, умовно)',1.19,7.12,ZB,0,1.02,1.90,0,mat('Антрацит',(.06,.065,.07),.4),.27)
use('1 поверх')
door('Вхідні двері (наявні, темні)',1.05,7.12,0,0,1.0,2.15,0,mat('Антрацит',(.06,.065,.07),.4),.27)
# ---------- slabs, floors
def slab(k,ze,op,FL,t=.25,over=None):
    pass
use('Підвал');NAME[:]=['Підлога']
box('стяжка',0,W,0,7.49,ZB-.12,ZB-.012,CONC);
for q in((2.45,W,1.05,7.49),(1.85,2.45,4.90,6.87),(1.52,2.45,1.05,2.05)):
    x=q[0]
    while x<q[1]-.01:
        xe=min(x+1,q[1]);y=q[2]
        while y<q[3]-.01:ye=min(y+1,q[3]);box('гумова плита 1000x1000x10',x+.0008,xe-.0008,y+.0008,ye-.0008,ZB-.012,ZB,RUB,.0012,1);y=ye
        x=xe
for q in((0,1.52,0,6.87),(1.52,2.45,0,1.05),(1.52,2.45,2.05,4.90),(1.52,1.85,4.90,6.87)):box('керамограніт',*q,ZB-.012,ZB,TILE)
box('керамограніт',2.45,W,0,1.05,ZB-.012,ZB,TILE)
def slabs(z,holes,M,Mceil,k,kc,ceil_holes=None,dmax=7.49):
    """decompose slab with rectangular holes"""
    xs=sorted({0,W,*[h[0] for h in holes],*[h[1] for h in holes]});ds=sorted({0,dmax,*[h[2] for h in holes],*[h[3] for h in holes]})
    for a,b in zip(xs,xs[1:]):
        for c,d in zip(ds,ds[1:]):
            if any(h[0]<=a and h[1]>=b and h[2]<=c and h[3]>=d for h in holes):continue
            use(k);NAME[:]=['Перекриття'];box('плита',a,b,c,d,z-.23,z-.014,CONC)
            if M:NAME[:]=['Підлога'];box('чистове покриття',a,b,c,d,z-.014,z,M)
            use(kc,True);NAME[:]=['Стеля'];box('гіпсокартон',a,b,c,d,z-.25,z-.23,Mceil)
slabs(0,[(2.30,W,0,.87)],None,CEIL,'1 поверх','Підвал')
slabs(Z2,[(2.66,W,0,.97),(4.54,W,.97,1.47)],None,CEIL,'2 поверх','1 поверх')
slabs(Z3,[(2.66,W,0,.97),(4.54,W,.97,1.47)],None,CEIL,'Мансарда','2 поверх',dmax=7.53)
use('Мансарда',True);NAME[:]=['Стеля'];box('гіпсокартон',0,W,0,7.53,8.70,8.72,CEIL)
use('1 поверх');NAME[:]=['Підлога']
box('плитка',1.69,W,.97,6.87,-.014,0,TILEF);box('плитка',3.0,W,6.87,7.49,-.014,0,TILEF);box('плитка',0,1.69,2.22,4.6,-.014,0,TILEF)
box('плитка передпокою',0,1.69,4.6,7.1,-.014,0,TILEF);box('плитка с/в',0,1.55,0,2.1,-.014,0,TILEF);box('підсходова',1.69,2.30,0,.97,-.014,0,TILEF)
use('2 поверх');NAME[:]=['Підлога']
box('ламінат',1.68,W,1.47,2.11,Z2-.014,Z2,LAM);box('ламінат',1.68,4.54,.97,1.47,Z2-.014,Z2,LAM);box('ламінат',1.68,2.66,0,.97,Z2-.014,Z2,LAM)
box('ламінат',0,2.86,2.11,6.87,Z2-.014,Z2,LAM);box('ламінат',2.86,W,2.11,7.49,Z2-.014,Z2,LAM);box('плитка с/в',0,1.55,0,2.11,Z2-.014,Z2,TILEB)
use('Мансарда');NAME[:]=['Підлога']
box('ламінат',0,2.66,0,.97,Z3-.014,Z3,LAM);box('ламінат',0,4.54,.97,1.47,Z3-.014,Z3,LAM);box('ламінат',0,W,1.47,7.53,Z3-.014,Z3,LAM)
# edge trims of stair openings
for k,z in(('2 поверх',Z2),('Мансарда',Z3)):
    use(k);NAME[:]=['Торець перекриття'];box('облицювання',2.655,4.54,.965,.985,z-.25,z,WALL);box('облицювання',4.53,4.55,.97,1.47,z-.25,z,WALL);box('облицювання',4.54,W,1.465,1.485,z-.25,z-.18,WALL)
# ---------- partitions
use('1 поверх');NAME[:]=['Перегородка с/в']
walld('п',1.55,1.69,0,2.22,0,2.8,WALL,[(1.17,1.97,0,2.05)]);box('п',0,1.55,2.10,2.22,0,2.8,WALL)
door('Двері Korfad SD (під фарбування) 700x2000',1.62,1.57,0,-90,.8,2.05,0,WHITE,.14)
NAME[:]=['Перегородка передпокою 2,30 м (збудована)'];box('п',1.70,1.80,4.57,6.87,0,2.8,WALL)
use('2 поверх');NAME[:]=['Перегородка 2 пов.']
walld('п',1.54,1.68,0,2.11,Z2,Z2+2.8,WALL,[(1.20,2.00,Z2,Z2+2.05)])
wallx('п',0,W,2.11,2.23,Z2,Z2+2.8,WALL,[(1.83,2.71,Z2,Z2+2.05),(3.17,4.05,Z2,Z2+2.05)]);walld('п',2.86,3.02,2.23,6.87,Z2,Z2+2.8,WALL);box('п',2.99,3.02,6.87,7.49,Z2,Z2+2.8,WALL)
door('Двері Korfad SD 700x2000 (с/в 2 пов.)',1.61,1.60,Z2,-90,.8,2.05,0,WHITE,.14)
door('Двері Korfad SD 800x2000 (спальня)',2.27,2.17,Z2,0,.88,2.05,0,WHITE,.12)
door('Двері Korfad SD 800x2000 (дитяча)',3.61,2.17,Z2,0,.88,2.05,0,WHITE,.12)
use('Мансарда');NAME[:]=['Перегородка мансарди']
wallx('п',0,W,2.45,2.57,Z3,Z3+2.6,WALL,[(3.50,4.95,Z3,Z3+2.3)]);walld('п',2.45,2.55,0,2.45,Z3,Z3+2.6,WALL,[(1.15,2.05,Z3,Z3+2.05)])
door('Двері Korfad SD 800x2000 (гардероб)',2.50,1.60,Z3,90,.9,2.05,0,WHITE,.10)
with at('Скляна перегородка з дверима (на замовлення, чорний профіль)',0,0,Z3):
    box('рама',3.50,4.05,2.49,2.53,2.26,2.3,BLACK);box('рама',3.5,3.54,2.49,2.53,0,2.3,BLACK);box('рама',3.5,4.05,2.49,2.53,0,.05,BLACK);box('рама',4.03,4.07,2.49,2.53,0,2.3,BLACK);box('рама',3.54,4.03,2.495,2.525,1.0,1.03,BLACK);box('скло',3.54,4.03,2.506,2.514,.05,2.26,GLASS)
door('Скляні двері 880x2300',4.51,2.51,Z3,180,.88,2.30,62,BLACK,.10,'r',True)
use('Підвал');NAME[:]=['Перегородка пральні']
box('п',1.42,1.52,0,2.05,ZB,-.25,WALL);wallx('п',0,1.42,1.95,2.05,ZB,-.25,WALL,[(.62,1.34,ZB,ZB+1.90)])
door('Двері Korfad SD 700x1850 (пральня, під розмір)',.98,2.0,ZB,0,.72,1.90,70,WHITE,.10)
# ---------- stairs
def stair(z,r,name,solid):
    NAME[:]=[name]
    piv=(2.66,.97);x0=1.69
    def tread(pts,zt,th=.30):
        poly('бетон',pts,zt-th,zt-.03,WALL);poly('проступ, ламінат',pts,zt-.03,zt,LST)
    def riser(P,zt,a0):
        # ламінат на вертикальній грані забіжної сходинки (ребро від осі повороту до стіни)
        (x0,d0),(x1,d1)=P[0],P[1];t=math.radians(a0);nx,nd=.009*math.sin(t)*-1,-.009*math.cos(t)
        poly('підсходинок, ламінат',[(x0,d0),(x1,d1),(x1+nx,d1+nd),(x0+nx,d0+nd)],zt-r,zt-.029,LST2)
    def sector(px,pd,a0,a1,rect):
        # ray from pivot clipped to rect edges; angles in deg, plan (x right, d up = -): use dir (cos, -sin) => toward back wall
        def hit(a):
            c,s=math.cos(math.radians(a)),math.sin(math.radians(a));t=1e9
            if c>1e-6:t=min(t,(rect[1]-px)/c)
            if c<-1e-6:t=min(t,(rect[0]-px)/c)
            if s>1e-6:t=min(t,(pd-rect[2])/s)
            return (px+c*t,pd-s*t),a
        P=[(px,pd),hit(a0)[0]]
        cor=[(x,d) for x in rect[:2] for d in (rect[2],)]
        for x,d in sorted(cor,key=lambda q:math.degrees(math.atan2(pd-q[1],q[0]-px)),reverse=a1<a0):
            an=math.degrees(math.atan2(pd-d,x-px))
            if min(a0,a1)+.01<an<max(a0,a1)-.01:P.append((x,d))
        P.append(hit(a1)[0]);return P
    for i in range(3):P=sector(2.66,.97,180-30*i,150-30*i,(1.69,2.66,0));tread(P,z+r*(i+1),.30 if not solid else r*(i+1));riser(P,z+r*(i+1),180-30*i)
    g=(4.54-2.66)/8
    for i in range(8):
        a=2.66+g*i;zt=z+r*(4+i)
        box('проступ, ламінат з профілем Incizo',a-.024,a+g-.001,0,.975,zt-.03,zt,LST,.006,4);box('підсходинок, ламінат',a-.009,a+.002,0,.972,zt-r,zt-.029,LST2)
        poly('бетон',[(a,zt-.03),(a+g,zt-.03),(a+g,zt-.03-.22+.0),(a,zt-.03-.22-r)],.0,.97,WALL,'xz')
    for i in range(3):P=sector(4.54,.97,90-30*i,60-30*i,(4.54,W,0));tread(P,z+r*(12+i),.27);riser(P,z+r*(12+i),90-30*i)
    for i in range(2):
        d=.97+.25*i;zt=z+r*(15+i);box('проступ, ламінат з профілем Incizo',4.54,W,d-.024,d+.249,zt-.03,zt,LST2,.006,4);box('підсходинок, ламінат',4.54,W,d-.009,d+.002,zt-r,zt-.03,LST2);box('бетон',4.54,W,d,d+.25,zt-.20,zt-.03,WALL)
R=3.05/17
def rail(name,seg,h=.95,step=.10):
    """seg: list of ((x,d,z),(x,d,z)) handrail base lines (nosing level)"""
    NAME[:]=[name]
    for a,b in seg:
        L=math.dist(a,b);n=max(1,math.ceil(math.hypot(b[0]-a[0],b[1]-a[1])/step))
        tube('поручень (дуб)',[(a[0],a[1],a[2]+h),(b[0],b[1],b[2]+h)],.021,OAK,smooth=False)
        tube('нижня тятива',[(a[0],a[1],a[2]+.09),(b[0],b[1],b[2]+.09)],.009,BLACK,smooth=False)
        for i in range(n+1):
            t=i/n;p=[a[j]+(b[j]-a[j])*t for j in range(3)];cyl('стійка Ø12',p[0],p[1],p[2]-(.0 if i in(0,n) else -.09),p[2]+h-.01,.006,BLACK,seg=12)
def slats(name,p,q,zlo,zhi,pitch=.09,w=.025,dep=.04):
    """вертикальні рейки від підлоги (сходинки) до стелі; zlo(t) низ, zhi верх"""
    NAME[:]=[name];ax=0 if abs(q[0]-p[0])>abs(q[1]-p[1]) else 1;L=abs(q[ax]-p[ax]);n=max(1,round((L-w)/pitch));s=1 if q[ax]>p[ax] else -1
    for i in range(n+1):
        c=p[ax]+s*(w/2+(L-w)*i/n);t=abs(c-p[ax])/L;z0=zlo(c)
        if zhi-z0<.03:continue
        a=(c-w/2,c+w/2,p[1]-dep/2,p[1]+dep/2) if ax==0 else (p[0]-dep/2,p[0]+dep/2,c-w/2,c+w/2)
        box('рейка 40x25',*a,z0,zhi,SLATW,.002,1)
def hand(name,pts,h=.90):
    NAME[:]=[name];P=[(x,d,z+h) for x,d,z in pts];tube('поручень пристінний Ø40',P,.02,SLATW,smooth=False)
    for a,b in zip(P,P[1:]):
        L=math.dist(a,b)
        for t in ((.12,.5,.88) if L>1.2 else (.5,) if L>.4 else ()):
            x,d,z=[a[j]+(b[j]-a[j])*t for j in range(3)];side=x>W-.12
            tube('кронштейн',[(x,d,z-.015),(x,d,z-.05),(W-.002 if side else x,d if side else .002,z-.05)],.006,BLACK)
def nose(c):return R*(4+math.floor((c-2.66)/((4.54-2.66)/8)+1e-6))
def handline(z):return [(2.60,.06,z+R*3.5),(4.54,.06,z+R*11.7),(5.30,.06,z+R*12.9),(W-.06,.30,z+R*13.4),(W-.06,.97,z+R*14.9),(W-.06,1.40,z+R*16.6)]
use('1 поверх');stair(0,R,'Сходи 1→2 (наявний бетон + ламінат)',True)
NAME[:]=['Стінка під сходами']
g=(4.54-2.66)/8
poly('п',[(2.66,0),(4.62,0),(4.62,R*12-.25),(4.54,R*12-.25),(2.66,R*4-.25-R)],.87,.96,WALL,'xz')
box('п',4.62,W,.87,.96,1.85,Z2-.25-.0,WALL);box('п',5.30,W,.87,.96,0,1.85,WALL)
for q in((4.62,4.64),(5.28,5.30)):box('рама отвору',*q,.87,.96,0,1.85,BLACK)
box('рама отвору',4.62,5.30,.87,.96,1.83,1.85,BLACK)
slats('Огорожа сходів 1→2, рейки до стелі, просвіт 65 мм',(2.66,.94),(4.54,.94),nose,Z2-.02);hand('Поручень пристінний 1→2',handline(0))
use('2 поверх');stair(Z2,R,'Сходи 2→мансарда (наявний бетон + ламінат)',True)
slats('Огорожа 2 пов., рейки до стелі, просвіт 65 мм',(2.66,1.005),(4.52,1.005),lambda c:Z2,Z3-.25);slats('Огорожа 2 пов., рейки до стелі, просвіт 65 мм',(4.50,1.08),(4.50,1.47),lambda c:Z2,Z3-.25);hand('Поручень пристінний 2→3',handline(Z2))
use('Мансарда')
slats('Огорожа мансарди, рейки до стелі, просвіт 65 мм',(2.62,1.005),(4.52,1.005),lambda c:Z3,8.70);slats('Огорожа мансарди, рейки до стелі, просвіт 65 мм',(4.50,1.08),(4.50,1.47),lambda c:Z3,8.70);slats('Огорожа мансарди, рейки до стелі, просвіт 65 мм',(2.62,.03),(2.62,.96),lambda c:Z3,8.70)
use('Підвал');NAME[:]=['Сходи в підвал (наявні)'];rb=2.25/11;gb=(4.54-2.42)/9
box('площадка',4.54,W,0,.87,-rb-.2,-rb,CONC)
for i in range(9):
    a=4.54-gb*(i+1);zt=-rb*(i+2);poly('бетон',[(a,zt),(a+gb,zt),(a+gb,zt-.2+.0),(a,zt-.2-rb)] if zt-.2-rb>ZB else [(a,zt),(a+gb,zt),(a+gb,max(ZB,zt-.2)),(a,ZB)],0,.87,CONC,'xz')
    box('проступ, ламінат',a-.012,a+gb,0,.87,zt,zt+.012,LST,.004);box('протиковзка смуга',a+.01,a+.05,.03,.84,zt+.012,zt+.0135,BLACK)
slats('Огорожа сходів у підвал, рейки до стелі',(2.46,.892),(4.53,.892),lambda c:ZB+rb*(1+math.floor((c-2.42)/gb+1e-6))-.10,-.25);NAME[:]=['Поручень пристінний у підвал'];tube('поручень пристінний Ø40',[(2.46,.06,ZB+rb*.8+.9),(4.50,.06,-rb*1.5+.9)],.02,SLATW)
# ---------- акцентна стіна сходів 2→3: сланець
def stonewall(n,x0,x1,z0,z1):
    """рельєф з карти висот, крок 12 мм, до 6 мм"""
    import numpy as np
    from PIL import Image
    H=np.asarray(Image.open(T+'slate_h.png').convert('L')).astype(float)/255;N=H.shape[0]
    a=int((x1-x0)/.012);b=int((z1-z0)/.012);X=np.linspace(x0,x1,a+1);Z=np.linspace(z0,z1,b+1)
    bm=bmesh.new();g=[[bm.verts.new((x,-(.003+.0045*H[N-1-int(z/2.44*N)%N,int(x/2.44*N)%N]),z)) for x in X] for z in Z]
    for j in range(b):
        for i in range(a):bm.faces.new((g[j][i],g[j][i+1],g[j+1][i+1],g[j+1][i]))
    NAME[:]=['Акцентна стіна сходів'];from lib import _obj as O_
    o=O_(bm,n,SLATE,True);uv=o.data.uv_layers[0].data
    for l in o.data.loops:c=o.data.vertices[l.vertex_index].co;uv[l.index].uv=(c.x/2.44,c.z/2.44)
use('2 поверх');stonewall('сланець 2 пов.',1.68,W,Z2,Z3-.0);use('Мансарда');stonewall('сланець 3 пов.',2.55,W,Z3,8.70)
# ---------- exterior
use('Фасад і ділянка');ZG=-1.45
NAME[:]=['Ґанок'];box('плита ґанку',-.0,2.72,7.27,8.47,-.18,-.0,CONC,.01)
box('керамограніт R11',0,2.72,7.27,8.47,0,.012,TILE)
for i in range(7):box('сходинка',1.05,2.35,8.47+.29*i,8.47+.29*(i+1),ZG,-.18-.207*i+.0,CONC,.006)
box('підпір.стінка',2.45,2.6,7.92,8.47,ZG-.8,-.18,PLIN)
NAME[:]=['Балкон'];box('плита',0,2.72,7.27,8.47,Z2-.17,Z2,CEIL,.01);box('керамограніт',0,2.70,7.27,8.45,Z2,Z2+.012,TILE)
def xrail(n,segs,z,h):
    NAME[:]=[n]
    for a,b in segs:
        k=math.ceil(math.dist(a,b)/.105)
        for zz in(z(0)+0,):pass
        for i in range(k+1):
            t=i/k;p=(a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t);zb=z(t);cyl('стійка',p[0],p[1],zb+.0,zb+h,.007 if i%8 else .014,BLACK,seg=10)
        tube('поручень',[(a[0],a[1],z(0)+h),(b[0],b[1],z(1)+h)],.02,BLACK,smooth=False)
        tube('низ',[(a[0],a[1],z(0)+.09),(b[0],b[1],z(1)+.09)],.01,BLACK,smooth=False)
xrail('Огорожа балкона h=1,1, крок ≤110 мм',[((0,8.42),(2.66,8.42)),((2.66,8.42),(2.66,7.95))],lambda t:Z2,1.1)
xrail('Огорожа ґанку h=1,0',[((0,8.42),(1.0,8.42)),((2.66,8.42),(2.66,7.95)),((2.40,8.42),(2.66,8.42))],lambda t:0,1.0)
for x in(1.05,2.37):xrail('Поручень зовнішніх сходів',[((x,8.47),(x,10.45))],lambda t:-.05-(1.40)*t,.95)
NAME[:]=['Фасад'];
for x in(-.25,W):
    box('пілон',x-.04,x+.29,7.27,8.55,ZG-.1,8.30,FACW)
cyl('ринва вертикальна',-.02,8.60,-1.3,8.2,.05,DARK);cyl('ринва вертикальна',W+.22,8.60,-1.3,8.2,.05,DARK)
from lib import _obj as RO
def roof(x0,x1):
    box('підшивка карниза',x0,x1,7.6,8.75,8.30,8.36,DARK);box('лобова дошка',x0,x1,8.75,8.78,8.28,8.50,DARK)
    poly('покрівля',[(x0,0),(x1,0),(x1,1),(x0,1)],0,.01,DARK) if 0 else None
    for pts in ([(8.95,8.44),(3.7,10.89),(3.7,10.97),(8.95,8.52)],[(3.7,10.89),(-.60,8.88),(-.60,8.96),(3.7,10.97)]):
        bm=bmesh.new();A=[bm.verts.new((x0,-q[0],q[1])) for q in pts];B=[bm.verts.new((x1,-q[0],q[1])) for q in pts];bm.faces.new(A);bm.faces.new(B[::-1])
        for q in range(4):bm.faces.new((A[q],A[(q+1)%4],B[(q+1)%4],B[q]))
        bmesh.ops.recalc_face_normals(bm,faces=bm.faces[:]);RO(bm,'покрівля (умовний схил 25°)',DARK)
    cyl('жолоб',8.83,0,0,0,0,DARK) if 0 else tube('жолоб',[(x0,8.84,8.40),(x1,8.84,8.40)],.065,DARK,smooth=False)
roof(-.25,W+.25)
box('парапет між секціями',-.29,.04,7.3,8.7,8.36,8.62,DARK);box('парапет між секціями',W,W+.29,7.3,8.7,8.36,8.62,DARK)
box('заповнення над мансардою',0,W,7.53,7.92,8.70,8.75,FAC)
NAME[:]=['Ділянка (умовно)']
box('газон',2.8,W+.29,7.92+.0,16,ZG-.3,ZG,GRASS);box('приямок підлога',0,2.45,7.27,9.6,ZB-.1,ZB-.005,CONC)
box('доріжка',0,2.8,10.5,16,ZG-.3,ZG,PAVE);box('стінка приямка',0,1.05,9.6,9.75,ZB,ZG+.15,CONC);box('засипка',0,1.05,9.75,10.5,ZG-.3,ZG,GRASS)
box('бордюр',2.72,2.8,9.0,16,ZG-.2,ZG+.05,CONC)
box('земля',-9,15,16,40,ZG-.3,ZG-.02,PAVE)
# neighbours: simplified continuation
use('Сусідні секції (умовно)');NAME[:]=['Сусід (умовно)']
P=W+.25+.04
DG=mat('Темне скло сусідів',(.05,.06,.075),.06,.0,coat=1)
for s in(-1,1):
    o=s*(P)
    box('стіна R',2.6+o,W+o-.0,7.6,7.92,-.2,8.4,FAC);box('стіна L',0+o,2.6+o,7.1,7.27,-.2,Z3-.25,FACW);box('стіна Lm',0+o,2.6+o,7.6,7.92,Z3-.25,8.4,FAC);box('цоколь',o,W+o,7.0,7.9,-3,-.2,PLIN)
    for (a,b,c,d,e) in((3.26,5.41,.12,2.3,7.92),(3.24,5.4,Z2+.35,Z2+2.4,7.92),(.52,2.27,Z3+.8,Z3+1.75,7.92),(3.53,5.28,Z3+.8,Z3+1.75,7.92),(.25,2.35,Z2+.1,Z2+2.42,7.27)):
        box('рама',a+o,b+o,e-.02,e+.01,c,d,PVC);m=(a+b)/2
        for q in((a,m),(m,b)):box('скло',q[0]+o+.06,q[1]+o-.06,e+.0,e+.014,c+.06,d-.06,DG)
    box('двері',.55+o,1.55+o,7.25,7.29,0,2.15,DARK)
    box('підшивка',o,2.6+o,7.1,7.92,Z3-.30,Z3-.24,FACW)
    box('бік ніші',2.6+o,2.72+o,7.1,7.62,-.2,Z3-.25,FACW)
    box('балкон',o,2.72+o,7.27,8.47,Z2-.17,Z2,CEIL);box('ґанок',o,2.72+o,7.27,8.47,-.18,0,CONC)
    box('пілон',(W if s>0 else -.25)+o,(W+.29 if s>0 else .04)+o,7.27,8.55,ZG-.1,8.3,FACW)
    roof(o-.25,W+o+.25);box('газон',o-.0,W+o+.0,8.5,16,ZG-.3,ZG,GRASS)
NAME[:]=['']

# трава: пучки стеблин (екземпляри одного меша)
import random as _r
GRB=[mat(f'Трава {i}',c,.6) for i,c in enumerate([(.10,.17,.045),(.14,.21,.06),(.19,.23,.085)])]
def _tuft(seed,n=420,a=.5):
    R=_r.Random(seed);bm=bmesh.new()
    for i in range(n):
        x,y=R.uniform(0,a),R.uniform(0,a);h=R.uniform(.03,.065);t=R.uniform(0,6.28);w=R.uniform(.0016,.003);l=R.uniform(.2,.9)*h;c,s=math.cos(t),math.sin(t)
        v=[bm.verts.new(q) for q in((x-w*s,y+w*c,0),(x+w*s,y-w*c,0),(x+w*.7*s+l*.35*c,y-w*.7*c+l*.35*s,h*.6),(x-w*.7*s+l*.35*c,y+w*.7*c+l*.35*s,h*.6),(x+l*c,y+l*s,h))]
        f=bm.faces.new(v[:4]);g=bm.faces.new((v[3],v[2],v[4]));f.material_index=g.material_index=R.choice((0,0,1,1,1,2))
    me=bpy.data.meshes.new('трава');bm.to_mesh(me);bm.free()
    for m in GRB:me.materials.append(m)
    return me
_T=[_tuft(i) for i in range(5)];_R=_r.Random(3)
def lawn(x0,x1,d0,d1,k):
    use(k);x=x0
    while x<x1-.25:
        d=d0
        while d<d1-.25:
            o=bpy.data.objects.new('Газон · трава',_R.choice(_T));q=_R.randrange(4)*math.pi/2
            o.matrix_world=Matrix.Translation((x+.25,-d-.25,ZG))@Matrix.Rotation(q,4,'Z')@Matrix.Translation((-.25,-.25,0))@Matrix.Diagonal((1,1,_R.uniform(.8,1.25),1));COL[0].objects.link(o);d+=.5
        x+=.5
lawn(2.85,W+.25,8.0,16,'Фасад і ділянка');lawn(-P,-.05,8.6,16,'Сусідні секції (умовно)');lawn(P,P+W,8.6,16,'Сусідні секції (умовно)')
NAME[:]=['']
