from arch import *
FR=FRK
FR2=mat('Фасади теплий сірий мат',(.40,.385,.36),.45)
STONE=noisebump(mat('Кварцова стільниця тепла світло-сіра',(.56,.53,.475),.32),60,.02)
STL=mat('Кварцовий фартух світлий',(.74,.71,.66),.3)
BG=mat('Чорне скло',(.008,.008,.009),.05,coat=1)
SOFA=noisebump(mat('JYSK sand',(.60,.53,.43),.95,sheen=.3),900,.5)
BOU=noisebump(mat('Тканина біла бук ле',(.78,.75,.69),.98,sheen=.4),500,.9,.004)
GREY=noisebump(mat('Тканина антрацит',(.10,.105,.11),.95,sheen=.2),900,.5)
GRN=noisebump(mat('Тканина оливкова',(.155,.18,.11),.95,sheen=.4),800,.5)
RUG=noisebump(mat('Килим вовняний',(.62,.575,.50),1,sheen=.2),260,1.,.012)
RUGD=noisebump(mat('Килим сірий',(.32,.32,.31),1),260,1.,.012)
LINEN=noisebump(mat('Постіль біла',(.82,.81,.78),.95,sheen=.2),120,.35,.004)
THROW=noisebump(mat('Плед',(.16,.19,.21),.98,sheen=.4),350,.9,.005)
CORD=noisebump(mat('Плетіння паперовий шнур',(.62,.5,.33),.9),700,.9)
def curt(n,x0,x1,d,z0,z1,M,axis='x',amp=.045,waves=None):
    bm=bmesh.new();L=x1-x0;w=waves or int(L/.13);N=w*10;r0=[];r1=[]
    for i in range(N+1):
        t=i/N;p=x0+L*t;q=d+amp*math.sin(t*w*2*math.pi)*(.8+.2*math.sin(i*.37))
        r0.append(bm.verts.new((p,-q,z0)));r1.append(bm.verts.new((p,-q,z1)))
    for i in range(N):bm.faces.new((r0[i],r0[i+1],r1[i+1],r1[i]))
    return _obj2(bm,n,M)
from lib import _obj as _obj2
def sheer():
    M=mat('Тюль',(.92,.91,.88),.9);nt=M.node_tree;p=nt.nodes['Principled BSDF'];o=[n for n in nt.nodes if n.type=='OUTPUT_MATERIAL'][0]
    tl=nt.nodes.new('ShaderNodeBsdfTranslucent');tl.inputs[0].default_value=(.9,.89,.86,1);tr=nt.nodes.new('ShaderNodeBsdfTransparent');a=nt.nodes.new('ShaderNodeMixShader');b=nt.nodes.new('ShaderNodeMixShader');a.inputs[0].default_value=.6;b.inputs[0].default_value=.42
    L=nt.links.new;L(p.outputs[0],a.inputs[1]);L(tl.outputs[0],a.inputs[2]);L(a.outputs[0],b.inputs[1]);L(tr.outputs[0],b.inputs[2]);L(b.outputs[0],o.inputs[0]);return M
SHEER=sheer();DRAPE=noisebump(mat('Портьєра льон',(.30,.315,.30),.95,sheen=.2),500,.4)
def curtains(x0,x1,d,z0,z1,open_=.30,M=None):
    NAME[:]=['Штори на стельовому карнизі'];M=M or DRAPE;L=x1-x0
    box('карниз',x0,x1,d-.05,d+.07,z1-.012,z1,WHITE);curt('тюль',x0+.05,x1-.05,d+.045,z0+.01,z1-.012,SHEER,amp=.02,waves=int(L/.09))
    w=L*open_/2
    curt('портьєра',x0,x0+w,d-.02,z0+.01,z1-.012,M,amp=.04,waves=max(3,int(w/.075)));curt('портьєра',x1-w,x1,d-.02,z0+.01,z1-.012,M,amp=.04,waves=max(3,int(w/.075)))
# ---------- products (front = facade side, rot 90 → faces +x, −90 → faces −x)
def fronts(x0,x1,dF,z0,z1,M,n=1,gap=.003,vert=True):
    for i in range(n):
        if vert:a=x0+(x1-x0)*i/n;b=x0+(x1-x0)*(i+1)/n;box('фасад',a+gap/2,b-gap/2,dF,dF+.019,z0+gap/2,z1-gap/2,M,.0015)
        else:a=z0+(z1-z0)*i/n;b=z0+(z1-z0)*(i+1)/n;box('фасад',x0+gap/2,x1-gap/2,dF,dF+.019,a+gap/2,b-gap/2,M,.0015)
def oven(x):
    with at('Bosch HBG378AB4 духова шафа 594x595x548',x,.0):
        box('корпус',-.28,.28,.03,.57,.13,.70,BLKP);box('скло',-.297,.297,.575,.595,.115,.71,BG,.003)
        box('дисплей',-.06,.06,.5952,.5956,.655,.68,mat('Дисплей',(.55,.75,1),.4,emit=2.5));box('шов',-.297,.297,.5945,.5958,.628,.631,BLACK)
        box('ручка',-.25,.25,.625,.637,.585,.603,CHR,.004)
        for s in(-.22,.22):box('кронштейн',s-.008,s+.008,.594,.63,.588,.6,CHR)
        for i in range(3):box('всередині',-.2,.2,.5951,.5953,.25+i*.1,.252+i*.1,mat('решітка',(.1,.1,.1),.3))
def bora(x,d,z):
    with at('Bosch PVS811B16E індукція з витяжкою 802x522',x,d,z):
        box('скло',-.401,.401,-.261,.261,0,.0075,BG,.002)
        g=mat('Розмітка',(.38,.38,.4),.4)
        for s in(-1,1):
            for q in(-.115,.115):
                for a in((s*.24-.1,s*.24+.1,q-.095,q-.094),(s*.24-.1,s*.24+.1,q+.094,q+.095)):box('зона',*a,.0074,.0077,g)
                for a in((s*.24-.1,s*.24-.099,q-.095,q+.095),(s*.24+.099,s*.24+.1,q-.095,q+.095)):box('зона',*a,.0074,.0077,g)
        box('витяжка',-.055,.055,-.2,.2,.0074,.0085,BLACK,.002)
        for i in range(17):box('решітка',-.045,.045,-.19+i*.0235,-.183+i*.0235,.0085,.0125,BLKP)
        box('сенсори',-.12,.12,-.255,-.235,.0075,.0077,g)
def faucet(x,d,z,rot=0):
    with at('Blanco Linus-S 525807 чорний мат, h 284, виліт 219',x,d,z,rot):
        cyl('основа',0,0,0,.05,.025,BLACK);tube('вилив',[(0,0,.04),(0,0,.2),(0,.02,.265),(0,.08,.284),(0,.15,.27),(0,.2,.235),(0,.215,.19)],.014,BLACK);cyl('лійка',0,.217,.13,.2,.017,BLACK);tube('важіль',[(.02,0,.035),(.09,0,.06)],.006,BLACK)
def tv(x,d,z,rot):
    with at('LG 65QNED83 1455x841x68',x,d,z,rot):
        box('екран',-.7275,.7275,.03,.068,-.4205,.4205,BG,.003);box('корпус',-.45,.45,0,.03,-.38,.05,BLKP,.005)
def chair(x,d,z,rot):
    with at('JYSK GUDERUP 530x540x770',x,d,z,rot):
        for s in(-1,1):
            tube('ніжка',[(s*.215,.245,0),(s*.21,.225,.44)],.014,OAK);tube('ніжка',[(s*.20,-.21,0),(s*.215,-.20,.42),(s*.235,-.17,.71)],.014,OAK);tube('царга',[(s*.21,.21,.40),(s*.21,-.19,.40)],.011,OAK)
        for q in(.215,-.195):tube('царга',[(-.21,q,.40),(.21,q,.40)],.011,OAK)
        cush('сидіння',-.225,.225,-.21,.235,.425,.465,CORD,.3)
        tube('спинка',[(-.25,.13,.705),(-.262,0,.71),(-.22,-.17,.735),(0,-.255,.755),(.22,-.17,.735),(.262,0,.71),(.25,.13,.705)],.0165,OAK)
        for s in(-.05,.0,.05):tube('шпиця',[(s*.8,-.195,.41),(s*1.3,-.245,.745)],.008,OAK)
def stool(x,d,z,rot):
    with at('IKEA STIG 304.984.18, сидіння 63 см',x,d,z,rot):
        for s in(-1,1):
            tube('ніжка',[(s*.19,.2,0),(s*.15,.15,.62)],.011,BLACK);tube('ніжка',[(s*.19,-.2,0),(s*.155,-.16,.62),(s*.15,-.19,.9)],.011,BLACK)
            tube('упор',[(s*.178,.185,.17),(s*.178,-.188,.17)],.008,BLACK)
        tube('упор',[(-.176,.183,.22),(.176,.183,.22)],.009,BLACK);cush('сидіння',-.18,.18,-.17,.17,.61,.635,BLKP,.4);tube('спинка',[(-.15,-.19,.895),(0,-.215,.9),(.15,-.19,.895)],.012,BLACK);box('спинка',-.14,.14,-.215,-.2,.80,.89,BLKP,.006)
def sofa(x,d,z,rot,side=1):
    """back along d=0; width 2.44; chaise depth 1.57 on side (+1 = local +x)"""
    with at('JYSK HVIDBJERG 2440x950/1570x840',x,d,z,rot):
        h=1.22;S=SOFA
        for q in(-1.1,-.3,.3,1.1):
            for e in(.08,.87):cyl('ніжка',q,e,0,.10,.016,BLACK)
        for e in(1.45,):cyl('ніжка',side*1.1,e,0,.10,.016,BLACK);cyl('ніжка',side*.45,e,0,.10,.016,BLACK)
        box('база',-h,h,.0,.95,.10,.29,S,.03,4);a,b=sorted((side*.32,side*h));box('база шезлонга',a,b,.9,1.57,.10,.29,S,.03,4)
        box('спинка',-h+.006,h-.006,.004,.17,.27,.68,S,.05,5)
        for s in(-1,1):box('підлокітник',s*h if s<0 else h-.17,-h+.17 if s<0 else h,0,.95,.27,.60,S,.05,5)
        a,b=sorted((side*.33,side*(h-.17)));cush('подушка сидіння шезлонга',a,b,.14,1.56,.27,.47,S,.16)
        a2,b2=sorted((-side*(h-.17),side*.33));m=(a2+b2)/2
        cush('подушка сидіння',a2,m,.14,.95,.27,.47,S,.17);cush('подушка сидіння',m,b2,.14,.95,.27,.47,S,.17)
        for p,q in((a2,m),(m,b2),(a,b)):
            cush('подушка спинки',p+.01,q-.01,.13,.36,.45,.85,S,.3)
def cushion(x,d,z,rot,M,s=.45,tilt=70):
    with at('Подушка (декор)',x,d,z,rot):
        o=pillow('подушка',s,s,.17,M);o.matrix_world=o.matrix_world@Matrix.Rotation(math.radians(-18),4,'X')
def oja(x,d,z,black=True,lm=2100,k=3000,rnd=True):
    M=BLACK if black else WHITE
    with at('Nordlux Oja 42 Ø424x23' if rnd else 'Nordlux Oja 29 Square IP54 294x294x23',x,d,z):
        if rnd:cyl('корпус',0,0,-.023,0,.212,M,seg=64);cyl('розсіювач',0,0,-.0245,-.020,.200,LEDM(k,5),seg=64);light('лампа','AREA',0,0,-.03,lm,k,.40)
        else:box('корпус',-.147,.147,-.147,.147,-.023,0,M,.004);box('розсіювач',-.138,.138,-.138,.138,-.0245,-.02,LEDM(k,6));light('лампа','AREA',0,0,-.03,lm,k,.27,shape='SQUARE')
def track(x,d0,d1,z,ps,targets):
    with at('Paulmann URail 230 В, шина 18x18',0,0,z):box('шина',x-.009,x+.009,d0,d1,-.018,0,BLACK)
    for p,t in zip(ps,targets):
        with at('Paulmann URail Aldan 5744990, 9 Вт, 480 лм',0,0,0):
            box('адаптер',x-.017,x+.017,p-.05,p+.05,z-.04,z-.018,BLACK,.003);cyl('вісь',x,p,z-.09,z-.04,.006,BLACK)
            P=Vector((x,-p,z-.115));v=(Vector((t[0],-t[1],t[2]))-P).normalized()
            o=cyl('корпус',0,0,-.085,.085,.045,BLACK,.04);o.matrix_world=Matrix.Translation(P)@v.to_track_quat('Z','Y').to_matrix().to_4x4()
            o.data.transform(Matrix.Rotation(math.pi,4,'X')) if 0 else None
            e=cyl('LED',0,0,.0852,.0865,.034,LEDM(3000,40));e.matrix_world=o.matrix_world.copy()
            q=P+v*.095;aim('лампа',(q.x,-q.y,q.z),t,480,3000,.035,50)
def ellen(x,d,ztop,drop):
    with at('Nordlux Ellen 40 48573003 Ø400x200 E27',x,d,ztop):
        cyl('чашка',0,0,-.025,0,.06,BLACK);cyl('кабель',0,0,-drop+.19,-.02,.003,BLACK,seg=8)
        INW=mat('Ellen всередині білий',(.85,.84,.8),.5)
        z=-drop;lathe('плафон',0,0,z,[(.2,0),(.196,.03),(.18,.075),(.15,.115),(.105,.145),(.055,.165),(.03,.175),(.03,.2),(0,.2)],BLACK);lathe('внутрішня',0,0,z,[(.197,0.001),(.193,.03),(.177,.073),(.147,.112),(.1,.14),(.05,.16),(0,.162)],INW)
        lathe('колба E27',0,0,z+.055,[(0,0),(.02,.003),(.03,.02),(.028,.04),(.014,.065),(.013,.09)],LEDM(2700,14));light('лампа E27','POINT',0,0,z+.045,806,2700,.03)
def omari(x,d,z,rot):
    with at('Nordlux Omari Round 2612501003, 3,2 Вт, 320 лм',x,d,z,rot):
        cyl('основа',0,0,0,.02,.04,BLACK,axis='d');tube('кронштейн',[(0,.02,0),(0,.07,.0)],.006,BLACK);cyl('голівка',0,.08,-.09,.03,.015,BLACK);aim('лампа',(0,.08,-.1),(0,.25,-1),320,3000,.015,70)
def strip(n,x0,x1,d,z,lmm=550,k=2700,down=True,axis='x',vis=True):
    L=x1-x0
    with at('Paulmann MaxLED 500 70549, 550 лм/м, 2700 K',0,0,0):
        if axis=='x':
            if vis:box(n,x0,x1,d-.005,d+.005,z,z+.003,LEDM(k,10))
            light(n,'AREA',(x0+x1)/2,d,z-.002 if down else z+.006,L*lmm,k,L,(0 if down else math.pi,0,0),shape='RECTANGLE',sy=.012)
        else:
            if vis:box(n,d-.005,d+.005,x0,x1,z,z+.003,LEDM(k,10))
            light(n,'AREA',d,(x0+x1)/2,z-.002 if down else z+.006,L*lmm,k,.012,(0 if down else math.pi,0,0),shape='RECTANGLE',sy=L)
def socket(x,d,z,rot,n=1,horiz=True):
    with at('Schneider Electric Asfora (антрацит)',x,d,z,rot):
        w=.071*n/2+.005;box('рамка',-w,w,0,.008,-.04,.04,BLKP,.003)
        for i in range(n):cyl('гніздо',(i-(n-1)/2)*.071,0,.0075,.0085,.02,BLACK,axis='d',seg=24)
def nswitch(x,d,z,rot):
    with at('Schneider Electric Asfora вимикач (антрацит)',x,d,z,rot):box('рамка',-.04,.04,0,.008,-.04,.04,BLKP,.003);box('клавіша',-.027,.027,.007,.011,-.027,.027,BLKP,.002)
def basin(x,d,z,rot,M=OAKH):
    with at('Geberit Smyle Square 500.256.01.8 500x410x160 + тумба',x,d,z,rot):
        vessel('умивальник',-.25,.25,0,.41,.70,.86,(.045,.045,.11,.035),.115,CER);cyl('злив',0,.215,.7455,.7475,.022,CHR)
        box('тумба',-.24,.24,0,.38,.28,.695,M,.003);box('шов',-.24,.24,.379,.3815,.486,.489,BLACK)
        cyl('змішувач',0,.055,.86,.98,.018,BLACK);tube('вилив',[(0,.055,.96),(0,.12,.97),(0,.17,.955)],.011,BLACK);tube('важіль',[(0,.055,.982),(0,.03,1.02)],.006,BLACK)
def ribs(n,L,z0,z1,x,d,rot):
    """Argenta Marlen Slat Aspen 40x120 вертикально; крок ребер 25 мм (оцінка за фото товару)"""
    with at(n,x,d,0,rot):
        box('основа',0,L,0,.006,z0,z1,RIBM);k=0;p=.025
        while k*p<L-.004:
            a=k*p;z=z0
            while z<z1-.01:e=min(z+1.2,z1);box('ребро',a+(.0012 if k%16==0 else .003),min(L,a+p-.003),.004,.013,z+(.001 if z>z0 else 0),e-.001,RIBM,.0025,3);z=e
            k+=1
BRONZ=mat('Матова бронза (brushed bronze)',(.52,.36,.19),.28,1)
CGINA=noisebump(mat('Сірий бетон Gina',(.255,.245,.22),.75),70,.12)
def gina(x0,x1,d1,cx,dep=.44):
    """підвісна тумба вздовж стіни d=d1 (фасад до −d), умивальник Tikamoon Gina Ø39x12, Finoris 260"""
    T0,T1=.71,.74;d0=d1-dep;cd=d1-.225
    with at('Тумба під умивальник 104x44 (на замовлення, шпон кухні)',0,0,0):
        r=.10;pts=[(x0,d1),(x0,d0)]+[(x1-r+r*math.sin(a*math.pi/16),d0+r-r*math.cos(a*math.pi/16)) for a in range(9)]+[(x1,d1)]
        poly('стільниця',pts,T0,T1,SLATW)
        q=[(x0+.0,d1),(x0,d0+.022)]+[(x1-.012-r+r*math.sin(a*math.pi/16),d0+.022+r-r*math.cos(a*math.pi/16)) for a in range(9)]+[(x1-.012,d1)];poly('корпус',q,.36,T0,SLATW)
        m=(x0+x1-.11)/2
        for a,b in((x0+.002,m-.0015),(m+.0015,x1-.114)):box('шухляда',a,b,d0+.004,d0+.022,.36,T0-.028,SLATW,.0015)
        box('щілина-ручка',x0,x1-.115,d0+.010,d0+.024,T0-.026,T0-.001,BLACK)
    with at('Tikamoon Gina Ø390x120, бетон',cx,cd,T1):
        lathe('чаша',0,0,0,[(0,.0),(.165,0),(.183,.006),(.191,.02),(.195,.05),(.195,.117),(.192,.12),(.183,.12),(.180,.116),(.178,.06),(.168,.040),(.13,.033),(0,.030)],CGINA,96);cyl('донний клапан',0,0,.031,.036,.033,CGINA)
    tx,td=cx-.235,d1-.085;ang=math.atan2(-(cd-td),cx-tx)
    with at('Hansgrohe Finoris 260, 76072140 brushed bronze',tx,td,T1,math.degrees(ang)):
        cyl('корпус',0,0,0,.31,.019,BRONZ);cyl('розетка',0,0,0,.006,.026,BRONZ)
        box('вилив',.0,.208,-.014,.014,.268,.284,BRONZ,.005,4);box('кінець виливу',.184,.208,-.014,.014,.256,.272,BRONZ,.004,3);box('важіль',-.01,.095,-.009,.009,.312,.324,BRONZ,.004,3)
    asset('decor.vase-ceramic',x0+.13,d1-.16,T1,0,.42,'ваза')
    with at('Рушник і мило (декор)',x0+.27,d1-.29,T1,12):box('рушник',-.10,.10,-.07,.07,0,.022,BOU,.009,4);box('рушник',-.097,.097,-.067,.067,.022,.042,BOU,.009,4);box('мило',-.035,.025,-.03,.02,.042,.068,mat('Мило',(.62,.52,.36),.6),.006,3)
def mirror(x,d,z,rot,r=.3):
    with at('Geberit Option Round Ø600 LED',x,d,z,rot):
        cyl('корпус',0,0,0,.025,r-.03,BLACK,axis='d',seg=64);cyl('дзеркало',0,0,.027,.034,r,MIR,axis='d',seg=64);tube('LED',[(r*.93*math.cos(a*math.pi/12),.0345,r*.93*math.sin(a*math.pi/12)) for a in range(24)],.005,LEDM(4000,9),cyclic=True)
        o=light('LED','AREA',0,.06,0,1100,4000,2*r-.04,(-math.pi/2,0,0));o.visible_glossy=False;tube('LED позаду',[((r-.02)*math.cos(a*math.pi/12),.012,(r-.02)*math.sin(a*math.pi/12)) for a in range(24)],.005,LEDM(4000,9),cyclic=True)
def wc(x,d,z,rot):
    with at('Geberit iCon Rimfree 355x530 + Sigma20',x,d,z,rot):
        box('інсталяція Geberit Duofix',-.40,.40,0,.16,0,1.14,TILEB);box('полиця',-.40,.40,-.0,.165,1.14,1.16,OAKH,.002)
        box('Sigma20',-.123,.123,.16,.172,.92,1.084,BLACK,.004);cyl('клавіша',-.05,1.0,.171,.176,.045,CHR,axis='d');cyl('клавіша',.065,1.0,.171,.176,.028,CHR,axis='d')
        def bowl(n,z0,z1,s,M):
            pts=[(-.1775*s,.16),(.1775*s,.16)]+[(.1775*s*math.cos(a*math.pi/14),.16+.35*s+.18*s*math.sin(a*math.pi/14)) for a in range(15)];poly(n,pts,z0,z1,M)
        for i in range(8):t=i/8;bowl('чаша',.08+.04*i+.0,.08+.04*(i+1),.62+.38*math.sin((t+.12)*math.pi/2),CER)
        bowl('сидіння',.402,.42,1,CER);bowl('кришка',.422,.436,.985,CER)
def pax(x,d,z,rot,w,M=None,n=None,dep=.60,h=2.36,openf=False,name='IKEA PAX / GULLABERG'):
    M=M or FR2
    with at(f'{name} {w*1000:.0f}x600x2360',x,d,z,rot):
        t=.018
        if not openf:
            box('корпус',-w/2,w/2,0,dep-.02,0,h,M,.002);n=n or round(w/.5)
            fronts(-w/2,w/2,dep-.019,.06,h,M,n)
            for i in range(n):
                s=1 if i%2==0 else -1;xx=-w/2+w*(i+.5)/n+s*(w/n/2-.035);box('ручка',xx-.006,xx+.006,dep,dep+.025,.95,1.35,BLACK,.003)
        else:
            k=max(1,round(w/1.0)) if w>.6 else 1;W1=w/k
            box('задня стінка',-w/2,w/2,0,.01,0,h,M)
            for i in range(k):
                a=-w/2+W1*i;b=a+W1
                for q in((a,a+t),(b-t,b)):box('боковина',*q,0,.58,0,h,M)
                for q in(.06,h-t):box('полиця',a+t,b-t,.01,.58,q,q+t,M)
                if i%2==0:
                    box('полиця',a+t,b-t,.01,.58,2.0,2.0+t,M);cyl('штанга',a+t,b-t,0,0,0,BLACK) if 0 else tube('штанга',[(a+t,.3,1.93),(b-t,.3,1.93)],.012,BLACK,smooth=False)
                    CL=[GREY,LINEN,SOFA,GRN,THROW,FR2]
                    nn=int((W1-.1)/.045)
                    for j in range(nn):
                        xx=a+.06+j*.045;hh=[.78,.95,.7,1.05,.82][(j*7)%5];box('одяг',xx,xx+.026,.07,.53,1.88-hh,1.88,CL[(j*5+i)%6],.012)
                    for q in range(2):box('шухляда',a+t+.003,b-t-.003,.02,.575,.09+q*.2,.28+q*.2,OAKH,.002)
                    strip('LED шафи',a+.05,b-.05,.54,2.0-.006,300,2700)
                else:
                    for q in(.45,.85,1.25,1.65,2.0):box('полиця',a+t,b-t,.01,.57,q,q+t,M)
                    for q in(.468,.868,1.268):
                        for j in range(int((W1-.1)/.34)):
                            for r in range(3+(j+int(q*10))%3):box('стос',a+.06+j*.34,a+.34+j*.34,.12,.5,q+r*.045,q+r*.045+.042,[LINEN,GREY,SOFA,GRN][(j+r+int(q*5))%4],.012)
                    strip('LED шафи',a+.05,b-.05,.54,2.0-.006,300,2700)
def bed(x,d,z,rot,w=1.96,L=2.09,hh=1.0,name='IKEA MALM 180x200 104.833.33 (2090x1960x1000)',M=None,two=True):
    M=M or OAKH
    with at(name,x,d,z,rot):
        box('узголів’я',-w/2,w/2,0,.05,0,hh,M,.004)
        for s in(-1,1):box('царга',s*w/2 if s<0 else w/2-.05,-w/2+.05 if s<0 else w/2,.05,L,.05,.38,M,.004)
        box('ізніжжя',-w/2+.05,w/2-.05,L-.04,L,.05,.38,M,.004)
        mw=w-.16;box('матрац',-mw/2,mw/2,.05,L-.05,.22,.50,LINEN,.05,5);duvet('ковдра',-mw/2-.012,mw/2+.012,.60,L-.055,.50,.24,LINEN)
        duvet('плед',-mw/2-.032,mw/2+.032,L-.66,L-.20,.572,.27,THROW,foot=False,amp=1.,th=.02,under=L-1.26)
        k=2 if two else 1
        for i in range(k):
            c=(i-(k-1)/2)*mw/k;p=mw/k-.12
            o=pillow('подушка',p,.46,.19,LINEN);o.matrix_world=o.matrix_world@Matrix.Translation((c,-.30,.585))@Matrix.Rotation(math.radians(-83),4,'X')
            with at('Подушка',c,.2,.80,0):
                o=pillow('подушка',min(.5,p-.06),.45,.16,[SOFA,GRN][z<5]);o.matrix_world=o.matrix_world@Matrix.Rotation(math.radians(-20),4,'X')
def nightstand(x,d,z,rot):
    with at('IKEA MALM комод 2 шухляди 400x480x550',x,d,z,rot):
        box('корпус',-.20,.20,0,.46,.0,.55,OAKH,.002)
        for a,b in((.03,.27),(.275,.515)):box('шухляда',-.198,.198,.46,.48,a,b,OAKH,.002)
def desk(x,d,z,rot,right=1):
    with at('IKEA LAGKAPTEN / ALEX 194.320.04 1400x600x730',x,d,z,rot):
        box('стільниця',-.7,.7,0,.6,.696,.73,OAKH,.003);a,b=(.30,.66) if right>0 else (-.66,-.30);box('ALEX',a,b,.01,.59,.02,.696,WHITE,.003)
        for i in range(5):box('шов',a,b,.589,.5915,.1+.12*i,.103+.12*i,BLACK)
        for e in(.05,.55):cyl('ніжка',-right*.64,e,0,.696,.02,BLACK)
def ochair(x,d,z,rot,M=GREY):
    with at('IKEA FLINTAN робоче крісло',x,d,z,rot):
        for i in range(5):
            a=i*2*math.pi/5;tube('хрестовина',[(0,0,.1),(.3*math.cos(a),.3*math.sin(a),.07)],.014,BLACK);cyl('ролик',.3*math.cos(a),.3*math.sin(a),0,.06,.025,BLKP)
        cyl('газліфт',0,0,.09,.43,.022,BLACK);cush('сидіння',-.25,.25,-.24,.25,.42,.52,M,.4);cush('спинка',-.23,.23,-.30,-.22,.58,1.0,M,.4);tube('кронштейн',[(0,-.1,.43),(0,-.29,.45),(0,-.31,.7)],.014,BLACK)
def laptop(x,d,z,rot):
    with at('Ноутбук (декор)',x,d,z,rot):
        box('база',-.16,.16,0,.22,0,.014,CHR,.004);o=box('екран',-.16,.16,-.004,.004,0,.21,BG,.002);o.matrix_world=o.matrix_world@Matrix.Rotation(math.radians(15),4,'X')
def ac(x,d,z,rot):
    with at('Mitsubishi Electric MSZ-AP25VGK 798x299x219',x,d,z,rot):box('корпус',-.399,.399,0,.219,0,.299,PVC,.03,5);box('жалюзі',-.36,.36,.19,.2195,.012,.05,mat('Сірий пластик',(.6,.6,.6),.4),.004)
def radiator(x,d,z,rot,L=1.2):
    with at('Purmo Compact C22 500x1200',x,d,z,rot):
        box('панель',-L/2,L/2,.03,.13,.12,.62,PVC,.006)
        for i in range(int(L/.04)):box('ребро',-L/2+.02+i*.04,-L/2+.036+i*.04,.129,.134,.14,.60,PVC,.002)
        for s in(-1,1):tube('підводка',[(s*L/2*.96,.08,0),(s*L/2*.96,.08,.13)],.009,CHR)
def drum(n,x,d,z,rot,dryer=False):
    with at(n,x,d,z,rot):
        dep=.636 if not dryer else .648
        box('корпус',-.299,.299,.0,dep-.03,.012,.845,WHITE,.008);cyl('люк',0,.44,dep-.032,dep-.005,.235,BLKP if dryer else CHR,axis='d',seg=64);cyl('скло',0,.44,dep-.006,dep+.004,.175,BG,axis='d',seg=64)
        box('панель',-.299,.299,dep-.031,dep-.026,.735,.84,WHITE,.002);box('дисплей',.05,.2,dep-.027,dep-.024,.76,.815,BG);cyl('ручка',-.02,.787,dep-.03,dep-.005,.027,CHR,axis='d')

def bunk(x,d,z,rot):
    with at('IKEA MYDAL двоярусне 90x200 (2060x970x1570)',x,d,z,rot):
        P=mat('MYDAL сосна біла',(.78,.76,.71),.5);w,L=.97,2.06
        for a in(-w/2,w/2-.07):
            for e in(0,L-.045):box('стійка',a,a+.07,e,e+.045,0,1.57,P,.004)
        for z0,rl in((.30,0),(1.10,1)):
            for a in(-w/2+.005,w/2-.03):box('царга',a,a+.025,.045,L-.045,z0-.07,z0+.03,P,.003)
            for e in(.01,L-.035):
                for q in(0,.17,.34):box('торцева планка',-w/2+.07,w/2-.07,e,e+.025,z0-.07+q,z0+.03+q,P,.003)
            for i in range(14):box('ламель',-w/2+.03,w/2-.03,.10+.14*i,.15+.14*i,z0-.03,z0-.012,P)
            box('матрац',-.44,.44,.045,L-.045,z0-.01,z0+.12,LINEN,.04,4);duvet('ковдра',-.40,.40,.60,L-.06,z0+.12,.06,LINEN,foot=False,amp=.8);duvet('плед',-.405,.405,1.30,1.86,z0+.165,.06,THROW if rl else GRN,foot=False,amp=.8,th=.03,under=.70);o=pillow('подушка',.66,.44,.15,LINEN);o.matrix_world=o.matrix_world@Matrix.Translation((0,-.30,z0+.19))@Matrix.Rotation(math.radians(-85),4,'X')
        for a in(-w/2+.005,w/2-.03):
            for q in(1.27,1.42):box('борт',a,a+.025,.045,L-.045 if a<0 else 1.50,q,q+.08,P,.003)
        with at('драбина',w/2+.012,1.77,0):
            for q in(-.19,.16):box('стійка',0,.025,q,q+.045,0,1.50,P,.003)
            for i in range(4):box('щабель',-.01,.03,-.15,.17,.26+.27*i,.30+.27*i,P,.004)
def sofabed(x,d,z,rot,side=1):
    with at('IKEA FRIHETEN кутовий диван-ліжко 2300x1510x660',x,d,z,rot):
        h=1.15;S=GREY
        box('база',-h,h,0,.88,.05,.28,S,.02,3);a,b=sorted((side*.41,side*h));box('шезлонг',a,b,.85,1.51,.05,.28,S,.02,3)
        box('спинка',-h+.006,h-.006,.004,.16,.25,.66,S,.04,5)
        for s in(-1,1):box('підлокітник',s*h if s<0 else h-.10,-h+.10 if s<0 else h,0,.88,.25,.60,S,.03,5)
        cush('сидіння шезлонга',*sorted((side*.42,side*(h-.10))),.14,1.50,.26,.44,S,.12);cush('сидіння',*sorted((-side*(h-.10),side*.41)),.14,.88,.26,.44,S,.12)
        a2,b2=sorted((-side*(h-.10),side*.41));m=(a2+b2)/2
        for p,q in((a2,m),(m,b2),sorted((side*.42,side*(h-.10)))):cush('подушка спинки',p+.01,q-.01,.12,.34,.43,.86,S,.3)
def kallax(x,d,z,rot):
    with at('IKEA KALLAX 1470x390x770',x,d,z,rot):
        for q in(0,.732):box('горизонталь',-.735,.735,0,.39,q,q+.038,OAKH,.002)
        for a in(-.735,.697):box('боковина',a,a+.038,0,.39,.038,.732,OAKH,.002)
        box('полиця',-.697,.697,.004,.388,.377,.393,OAKH)
        for q in(-.36,-.008,.344):box('перегородка',q,q+.016,.004,.388,.038,.732,OAKH)
        B=[mat('Гра синя',(.10,.17,.24),.5),mat('Гра теракот',(.33,.15,.09),.5),mat('Гра олива',(.18,.21,.12),.5),mat('Гра пісок',(.55,.47,.34),.5)]
        for i in range(4):
            for k in range(2):
                a=-.69+.352*i;z0=.04+.355*k
                if (i+k)%2:box('короб',a+.012,a+.325,.02,.38,z0+.003,z0+.32,mat('Короб сірий',(.24,.25,.24),.95),.01,3)
                else:
                    zz=z0+.002
                    for q in range(4):h=.045+.012*((q+i)%3);box('настільна гра',a+.02,a+.30-.02*(q%2),.05,.34,zz,zz+h,B[(q+i+k)%4],.002);zz+=h+.001
def treadmill(x,d,z,rot):
    with at('KingSmith WalkingPad A1 Pro 1432x547x129',x,d,z,rot):
        box('рама',-.2735,.2735,0,1.432,.02,.10,mat('Сірий пластик2',(.16,.165,.17),.4),.02,4);box('полотно',-.2075,.2075,.20,1.40,.10,.106,RUB)
        box('блок двигуна',-.2735,.2735,0,.19,.02,.129,BLKP,.02,4);box('дисплей',-.10,.10,.05,.12,.129,.1295,mat('Дисплей',(.55,.75,1),.4,emit=2.5));box('шарнір',-.2737,.2737,.80,.806,.02,.107,BLACK)
def hyper(x,d,z,rot):
    with at('Gorilla Sports гіперекстензія 1430x600x1015',x,d,z,rot):
        tube('рама',[(0,-.70,.04),(0,.70,.04)],.03,BLACK,smooth=False)
        for q,w in((-.70,.30),(.68,.24)):tube('опора',[(-w,q,.03),(w,q,.03)],.028,BLACK,smooth=False)
        tube('стійка',[(0,.45,.05),(0,.05,.80)],.03,BLACK,smooth=False);tube('тяга',[(0,-.55,.06),(0,.22,.50)],.028,BLACK,smooth=False)
        for s in(-1,1):cush('подушка стегна',s*.145-.115,s*.145+.115,-.05,.24,.905,.985,BLKP,.22,40,.35);cyl('валик',0,0,0,0,0,BLKP) if 0 else tube('ручка',[(0,.12,.72),(s*.27,.10,.76),(s*.28,.28,.80)],.014,CHR)
        tube('валики',[(-.26,-.48,.33),(.26,-.48,.33)],.05,BLKP,smooth=False);tube('валики',[(-.26,-.40,.20),(.26,-.40,.20)],.05,BLKP,smooth=False);box('упор стоп',-.22,.22,-.66,-.42,.09,.105,CHR,.004)
def press(x,d,z,rot):
    """head at rack (d=0), bench extends +d"""
    with at('WCG-002 лава 1120 + стійки 800-1400',x,d,z,rot):
        box('подушка',-.1325,.1325,-.12,1.0,.40,.46,BLKP,.03,4);tube('рама',[(0,-.05,.38),(0,.95,.38)],.025,BLACK,smooth=False)
        for q in(.02,.88):tube('ніжка',[(0,q,.38),(0,q,.03)],.022,BLACK,smooth=False);tube('опора',[(-.21,q,.025),(.21,q,.025)],.025,BLACK,smooth=False)
        for s in(-1,1):
            tube('стійка',[(s*.50,.02,0),(s*.50,.02,.98)],.026,BLACK,smooth=False);tube('основа',[(s*.50,-.28,.025),(s*.50,.30,.025)],.025,BLACK,smooth=False);box('гак',s*.50-.02,s*.50+.02,.02,.10,.95,.97,CHR);box('гак',s*.50-.02,s*.50+.02,.085,.10,.95,1.03,CHR)
        tube('стяжка',[(-.50,-.2,.05),(.50,-.2,.05)],.018,BLACK,smooth=False)
        cyl('гриф 1,8 м (окремо)',.055,.985,-.90,.90,.0125,CHR,axis='x',seg=20) if 0 else tube('гриф 1,8 м (окремо)',[(-.90,.055,.985),(.90,.055,.985)],.0135,CHR,smooth=False)
        for s in(-1,1):tube('диск',[(s*.66,.055,.985),(s*.70,.055,.985)],.17,BLKP,smooth=False);tube('диск',[(s*.705,.055,.985),(s*.735,.055,.985)],.13,BLKP,smooth=False)
def pullup(x,d,z,rot):
    """z = bar height"""
    with at('Corength турнік настінний 8736055, 1040, виліт 647',x,d,z,rot):
        for s in(-1,1):
            box('пластина',s*.30-.04,s*.30+.04,0,.008,-.58,.03,BLACK,.003);tube('консоль',[(s*.30,.008,0),(s*.30,.647,0)],.02,BLACK,smooth=False);tube('розкіс',[(s*.30,.008,-.54),(s*.30,.45,-.01)],.017,BLACK,smooth=False)
        tube('перекладина',[(-.52,.647,0),(.52,.647,0)],.016,BLACK,smooth=False)

DOOR_OPEN=85
DL,DM,DR=4.52,4.96,5.31   # петлі лівої стулки, стик, петлі правої стулки
def s_door():
    """прихований вхід у підвал як висока шафа: дві стулки 440 і 350 мм, 40 мм завтовшки, врівень з панелями, цоколь на полотні, петлі Tectus"""
    for st_ in('closed','open'):
        COL[0]=col('Вхід у підвал · '+('зачинено' if st_=='closed' else 'відчинено'),C['1 поверх']);o=st_=='open'
        for s,w,pos in((1,DM-DL,(DL,1.066 if o else .98,0,-170 if o else 0)),(-1,DR-DM,(DR,1.0 if o else .98,0,88 if o else 0))):
            with at(f'Вхід у підвал як шафа: стулка {w*1000-3:.0f}x2415x40',*pos):
                X=lambda p,q:(min(s*p,s*q),max(s*p,s*q))
                box('полотно',*X(.0015,w-.0015),0,.04,.006,2.42,FR,.0015);box('шов цоколя',*X(.0015,w-.0015),.0398,.0404,.10,.103,BLACK);box('цоколь на полотні',*X(.0015,w-.0015),.04,.044,.006,.10,FR)
                box('ручка-рейлінг',*X(w-.047,w-.035),.053,.065,.90,1.30,BLACK,.003)
                for z in(.92,1.27):box('кріпл.',*X(w-.046,w-.036),.04,.055,z,z+.01,BLACK)
                x=s*(w-.10);box('Häfele Planofit 407.90.011 випрямляч',x-.009,x+.009,-.004,0,.16,2.36,BLACK)
                for z in(.12,2.33):box('кінцівка',x-.018,x+.018,-.008,0,z,z+.06,BLACK,.002)
                for z in(.22,1.30,2.12):box('Simonswerk TECTUS TE 240 3D',*X(.0,.0016),.008,.032,z-.0775,z+.0775,BLACK)
    use('1 поверх')

_A=[mat('Арт '+str(i),c,.8) for i,c in enumerate(((.70,.66,.58),(.16,.21,.25),(.24,.27,.20),(.42,.24,.16),(.55,.48,.36),(.09,.10,.11)))]
import random
def art(x,d,z,rot,w=.7,h=.5,seed=1):
    r=random.Random(seed)
    with at('Картина абстрактна (декор)',x,d,z,rot):
        for a in((-w/2,-w/2+.015),(w/2-.015,w/2)):box('рама',*a,0,.025,-h/2,h/2,BLACK)
        for a in((-h/2,-h/2+.015),(h/2-.015,h/2)):box('рама',-w/2,w/2,0,.025,*a,BLACK)
        box('полотно',-w/2+.01,w/2-.01,.004,.010,-h/2+.01,h/2-.01,_A[0]);W1,H1=w/2-.03,h/2-.03
        for i in range(4):
            cx=r.uniform(-.55,.55)*W1;cz=-H1+(i+.2)*H1*.36;n=20;pts=[(-W1,-H1)]
            q=r.uniform(.6,1.6);ph=r.uniform(0,6);top=H1*(.55-.38*i)
            pts+=[(-W1+2*W1*k/n,min(H1,max(-H1+.005,top+H1*.22*math.sin(ph+q*3*k/n)+H1*.08*math.sin(5*k/n+i)))) for k in range(n+1)]+[(W1,-H1)]
            poly('шар',pts,.010+.0006*i,.0105+.0006*(i),_A[[4,2,1,5][i] if seed%2 else [4,3,1,2][i]],'xz')
        cyl('коло',W1*r.uniform(-.5,.5),H1*.62,.010,.0112,min(W1,H1)*.22,_A[3 if seed%2 else 0],axis='d',seg=48)
def books(x,d,z,rot,n=7,seed=1):
    r=random.Random(seed)
    with at('Книги (декор)',x,d,z,rot):
        q=-.12
        for i in range(n):t=r.uniform(.018,.036);h=r.uniform(.17,.24);box('книга',q,q+t,-.08,.07,0,h,_A[r.choice((0,1,2,3,4,5,1,2))],.002);q+=t+.001
def stack(x,d,z,rot,seed=1):
    r=random.Random(seed)
    with at('Книги (декор)',x,d,z,rot):
        q=0
        for i in range(3):t=r.uniform(.018,.03);w=r.uniform(.10,.13);box('книга',-w,w,-.08,.08,q,q+t,_A[r.choice((0,1,2,4))],.002);q+=t
