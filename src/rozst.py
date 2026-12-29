# аркуші 14–19: розстановка меблів і розгортки стін (виконується всередині dw.py)
def groups(coll,pref):
    L=[[list(o['b'][0]),list(o['b'][1])] for o in O if o['c']==coll and o['n'].startswith(pref)];ch=True
    while ch:
        ch=False
        for i in range(len(L)):
            for j in range(i):
                if all(L[i][0][k]-.05<=L[j][1][k] and L[j][0][k]-.05<=L[i][1][k] for k in(0,1)):
                    L[j]=[[min(L[i][0][k],L[j][0][k]) for k in range(3)],[max(L[i][1][k],L[j][1][k]) for k in range(3)]];L.pop(i);ch=True;break
            if ch:break
    return sorted(L,key=lambda q:(q[0][1],q[0][0]))
def cm(v):return f'{v*100:.0f}'
S_K='Кухня-вітальня'
RM={'Підвал':[('Пральня',0,1.42,0,1.95),('Зал',0,W,0,7.49)],
'1 поверх':[('Санвузол',0,1.55,0,2.10),('Передпокій',0,1.70,2.22,6.87),(S_K,1.80,W,.96,7.49)],
'2 поверх':[('Санвузол',0,1.54,0,2.11),('Спальня',0,2.86,2.23,6.87),('Дитяча',3.02,W,2.23,7.49)],
'Мансарда':[('Гардероб',0,2.45,0,2.45),('Відпочинок',0,W,2.57,7.53)]}
# (початок назви в моделі, підпис, модель, Ш×Г×В)
IT={'Підвал':[('Bosch WGG','Пральна машина','Bosch WGG244140','60×64×85'),('Bosch WQG','Сушильна машина','Bosch WQG235D00','60×65×84'),('Ecosoft','Пом’якшувач води','Ecosoft FU1018CAB','35×52×70'),
('Samsung GQ43','Телевізор 43″','Samsung GQ43Q8F','97×3×56'),('KingSmith','Бігова доріжка','WalkingPad A1 Pro','55×143×13'),('Schwinn','Велотренажер','Schwinn 800IC','78×139×132'),('Concept2','Гребний тренажер','Concept2 RowErg','61×244'),('BowFlex','Гантелі зі стійкою','BowFlex DB52','62×67×78'),('Gorilla Sports гіпер','Гіперекстензія','Gorilla Sports','60×143×102'),('WCG','Лава зі стійками','WCG-002, гриф 180','105×112'),('ATLETICA','Блокова станція','ATLETICA Monolit','107×21×197'),('Стійка для дисків','Стійка для дисків','умовна','46×40×98'),('IKEA BROR','Верстак','IKEA BROR','110×55×88'),('Purmo','Радіатор','Purmo Compact C22','120×10×50'),('Дзеркальна','Дзеркало','під замовлення','300×168')],
'1 поверх':[('Ravak','Ванна','Ravak Chrome','150×70×44'),('Geberit iCon','Унітаз з інсталяцією','Geberit iCon','36×53'),('Geberit Smyle','Умивальник з тумбою','Geberit Smyle Square','50×41'),
('IKEA LACK','Полиця','IKEA LACK','110×26×5'),('IKEA PAX (перед','Шафа','IKEA PAX','198×60×236'),('IKEA TJUSIG','Лава','IKEA TJUSIG','108×34×50'),
('Actona','Обідній стіл','Actona Nagano','Ø120×75'),('JYSK GUDERUP','Стілець','JYSK GUDERUP','53×54×77'),('Кухня: база','Ряд з мийкою й ПММ','на замовлення','142×60×91'),('Bosch KIN','Холодильник у шафі','Bosch KIN96VFD0','60×60×242'),('Кухня: півострів','Острів','на замовлення','204×90×91'),('IKEA STIG','Барний стілець','IKEA STIG','сидіння 63'),
('JYSK HVIDBJERG','Диван','JYSK HVIDBJERG','244×157×84'),('IKEA JAKOB','Журнальний стіл','IKEA JAKOBSFORS','Ø80×43'),('IKEA BEST','Тумба під ТВ','IKEA BESTÅ','180×42×38'),('LG 65','Телевізор 65″','LG 65QNED83','146×7×84')],
'2 поверх':[('Radaway','Душова скляна стінка','Radaway Modo New II','80×200'),('Geberit iCon','Унітаз з інсталяцією','Geberit iCon','36×53'),('Geberit Smyle','Умивальник з тумбою','Geberit Smyle Square','50×41'),
('IKEA PAX 1500','Шафа батьків','IKEA PAX','150×60×236'),('IKEA MALM 160','Ліжко 160×200','IKEA MALM','176×209×100'),('IKEA MALM комод','Тумбочка','IKEA MALM','40×48×55'),('IKEA NISSEDAL','Дзеркало','IKEA NISSEDAL','65×150'),
('IKEA MYDAL','Двоярусне ліжко','IKEA MYDAL','206×97×157'),('IKEA PAX 2000','Шафа дітей','IKEA PAX','200×60×236'),('IKEA TROFAST','Стелаж для іграшок','IKEA TROFAST','99×44×94'),('IKEA LAGK','Два столи','IKEA LAGKAPTEN / ALEX','по 140×60×73'),('IKEA FLINTAN','Робоче крісло','IKEA FLINTAN','Ø65'),('IKEA LACK','Полиця','IKEA LACK','110×26×5')],
'Мансарда':[('IKEA PAX (відкритий) 1000','Шафа відкрита','IKEA PAX','100×58×236'),('IKEA PAX (відкритий) 500','Шафа відкрита','IKEA PAX','50×58×236'),
('Corength','Турнік','Corength','104×65'),('IKEA KALLAX','Стелаж для ігор','IKEA KALLAX','147×39×77'),('IKEA LAGK','Стіл','IKEA LAGKAPTEN / ALEX','140×60×73'),('IKEA FLINTAN','Робоче крісло','IKEA FLINTAN','Ø65'),('IKEA FRIH','Диван-ліжко','IKEA FRIHETEN','230×151×66'),('IKEA JAKOB','Журнальний стіл','IKEA JAKOBSFORS','Ø80×43'),('IKEA BEST','Тумба під ТВ','IKEA BESTÅ','180×42×38'),('LG 65','Телевізор 65″','LG 65QNED83','146×7×84'),('Mitsubishi','Кондиціонер','Mitsubishi MSZ-AP25VGK','80×22×30')]}
def mark(x,y,n,r=3.0*mm):
    c.setFillColor(H('#3a2a20'));c.setStrokeColor(H('#ffffff'));c.setLineWidth(.8);c.circle(x,y,r,fill=1,stroke=1);c.setFillColor(H('#ffffff'));c.setFont('LB',7.6);c.drawCentredString(x,y-2.7,str(n))
BASE={'Підвал':ZB,'1 поверх':0,'2 поверх':Z2,'Мансарда':Z3}
TT={'Підвал':'Розстановка: підвал','1 поверх':'Розстановка: 1 поверх','2 поверх':'Розстановка: 2 поверх','Мансарда':'Розстановка: 3 поверх (мансарда)'}
def room(coll,q):
    cx,cd=(q[0][0]+q[1][0])/2,(q[0][1]+q[1][1])/2
    for r in RM[coll]:
        if r[1]-.06<=cx<=r[2]+.06 and r[3]-.06<=cd<=r[4]+.06:return r
    return RM[coll][-1]
for coll in('Підвал','1 поверх','2 поверх','Мансарда'):
    page(TT[coll],'М 1:35');v=V(24*mm,PH-36*mm,35,True);z=BASE[coll]
    plan(v,coll,z,extra=('Вхід у підвал · зачинено',) if coll=='1 поверх' else ())
    rows=[['№','Предмет і модель','Ш×Г×В, см','Від бічної стіни','Від тильної або фасадної']];n=0;M_=[];cur=None
    for pf,lab,mod,sz in IT[coll]:
        G_=groups(coll,pf)
        if pf=='IKEA PAX (відкритий) 1000':G_=[[[0,.72,z],[.58,1.72,z+2.36]],[[.72,0,z],[1.72,.58,z+2.36]],[[.72,1.86,z],[1.72,2.44,z+2.36]]]
        if pf=='Кухня: база':G_=[g_ for g_ in G_ if g_[1][0]-g_[0][0]>.3]
        assert G_,pf
        for q in G_:
            n+=1;r=room(coll,q);a,b=q;l,rr=a[0]-r[1],r[2]-b[0]
            dn=6.87 if r[4]==7.49 and coll!='2 поверх' and (a[0]+b[0])/2<3 else r[4];t,f=a[1]-r[3],dn-b[1]
            side=('лівої',l) if l<=rr else ('правої',rr);bk=('тильної',t) if t<=f else ('фасадної',f)
            fm=lambda s:f'{s[0]}: впритул' if s[1]<.025 else f'{s[0]}: {cm(s[1])}'
            low=a[2]-z;h_=f' (низ {cm(low)})' if low>.2 and pf[:9] not in('Geberit S','IKEA STIG') else ''
            if r[0]!=cur:cur=r[0];rows.append(['',f'<b>{cur}</b>','','',''])
            rows.append([str(n),f'{lab}, {mod}{h_}',sz,fm(side),fm(bk)]);M_.append((n,q,r,side,bk,dn))
    for n_,q,r,side,bk,dn in M_:
        a,b=q;cx,cd=(a[0]+b[0])/2,(a[1]+b[1])/2
        if side[1]>=.12:
            u=(r[1],a[0]) if side[0]=='лівої' else (b[0],r[2]);v.dim((u[0],cd),(u[1],cd),0,'A',sz=5.6)
        if bk[1]>=.12:
            u=(r[3],a[1]) if bk[0]=='тильної' else (b[1],dn);v.dim((cx,u[0]),(cx,u[1]),0,'A',sz=5.6,ax='v')
    pos=[]
    for n_,q,*_ in M_:
        x,y=v.p((q[0][0]+q[1][0])/2,(q[0][1]+q[1][1])/2)
        while any(math.hypot(x-X,y-Y)<6.2*mm for X,Y in pos):y-=2*mm
        pos.append((x,y));mark(x,y,n_)
    for r in RM[coll]:
        v.dim((r[1],r[4]),(r[2],r[4]),.0 if False else -.10,'D',f'{r[0]}: {cm(r[2]-r[1])}',sz=6.2);v.dim((r[1],r[3]),(r[1],r[4]),.10,'D',cm(r[4]-r[3]),sz=6.2,ax='v')
    flow(['#Як користуватися','Номер на плані відповідає рядку таблиці. Відступ відкладай від <b>готової стіни кімнати</b> до найближчого краю предмета: спершу від бічної, потім від тильної або фасадної. Тильна стіна на плані вгорі, фасадна внизу. Перед покупкою розміть місце малярною стрічкою на підлозі.',tab(rows,[7,66,28,29,33])],TX,YT,TWD)
class VM(V):
    """дзеркальний вид: u зростає ліворуч"""
    def p(s,u,w):return s.ox-u*s.k,s.oy+w*s.k
EL=[('Кухня-вітальня: стіна з телевізором','1 поверх','yz',(4.85,7.49),2.8,lambda b:b[0][0]>5.1,0,[('IKEA BEST','тумба'),('LG 65','телевізор')]),
('Кухня-вітальня: стіна з диваном','1 поверх','yz',(4.40,6.87),2.8,lambda b:1.79<b[0][0] and b[1][0]<3.5 and b[0][1]>4.3,1,[('JYSK HVID','диван'),]),
('Спальня: стіна з узголів’ям','2 поверх','yz',(2.23,6.87),2.8,lambda b:b[1][0]<2.2 and b[0][1]>2.2,1,[('IKEA PAX 1500','шафа'),('IKEA MALM комод','тумбочка'),('IKEA MALM 160','ліжко')]),
('Дитяча: стіна з ліжком і столами','2 поверх','yz',(2.23,7.49),2.8,lambda b:b[0][0]>4.5 and b[0][1]>2.2,0,[('IKEA MYDAL','двоярусне ліжко'),('IKEA LAGK','два столи'),('IKEA LACK','полиця')]),
('Дитяча: стіна з шафою','2 поверх','yz',(2.23,7.49),2.8,lambda b:b[0][0]>3.0 and b[1][0]<3.7 and b[0][1]>2.2,1,[('IKEA PAX 2000','шафа'),('IKEA TROF','стелаж')]),
('Відпочинок: стіна з телевізором','Мансарда','yz',(2.57,7.53),2.6,lambda b:b[0][0]>4.9 and b[0][1]>2.55,0,[('IKEA LAGK','стіл'),('IKEA BEST','тумба'),('LG 65','телевізор')]),
('Відпочинок: стіна з диваном і турніком','Мансарда','yz',(2.57,7.53),2.6,lambda b:b[1][0]<1.6 and b[0][1]>2.55,1,[('IKEA FRIH','диван-ліжко'),('Corength','турнік'),('Mitsub','кондиціонер')]),
('Зал: дзеркальна стіна','Підвал','yz',(0,7.49),2.0,lambda b:b[0][0]>4.55 and b[1][1]<7.4,0,[('KingSmith','доріжка'),('Concept2','гребний'),('Дзеркальна','дзеркало'),('Стійка для дисків','диски'),('Вентилятор','вентилятор')]),
('Зал: стіна з блоковою станцією та лавою','Підвал','xz',(0,W),2.0,lambda b:b[0][1]>5.35 and b[1][1]<7.75,1,[('IKEA BROR','верстак'),('ATLETICA','станція'),('WCG','лава, гриф 180')]),
('Зал: стіна з телевізором','Підвал','xz',(1.52,W),2.0,lambda b:b[1][1]<.95 and b[0][0]>1.5,0,[('Samsung GQ43','телевізор 43″')])]
SKIP=('Стіна','Фасадна','Перекриття','Підлога','Стеля','Перегородка','Штори','Килим','IKEA STOENSE','Акцентна','плінтус','Плитка','Сонце','Торець','Огорожа 2','Огорожа манс')
for si,(ttl,part) in enumerate((('Розгортки стін: вітальня, спальня, дитяча',EL[:5]),('Розгортки стін: відпочинок і тренажерний зал',EL[5:]))):
    page(ttl,'М 1:43')
    for i,(t,coll,ax,(u0,u1),hh,sel,mir,its) in enumerate(part):
        k=1000*mm/43;ox=(26 if i%2==0 else 222)*mm;oy=PH-(97+(i//2)*84)*mm;z=BASE[coll]
        v=(VM(ox+u1*k,oy-z*k,43) if mir else V(ox-u0*k,oy-z*k,43))
        v.poly([(u0,z),(u1,z),(u1,z+hh),(u0,z+hh)],'#faf9f7','#333333',.8)
        c.saveState();q=c.beginPath();q.rect(ox,oy,(u1-u0)*k,hh*k);c.clipPath(q,stroke=0)
        L=[o for o in O if o['c']==coll and sel(o['b']) and not any(o['n'].startswith(s) or (' · '+s) in o['n'] for s in SKIP) and o['b'][0][2]>=z-.05]
        dpt=0 if ax=='yz' else 1;far={'yz':1 if not mir else -1,'xz':-1 if not mir else 1}[ax]
        for o in sorted(L,key=lambda o:-far*(o['b'][0][dpt]+o['b'][1][dpt])):
            m=o['m'].lower();f='#c9ab8a' if any(s in m for s in('дуб','шпон','oak')) else '#5a5a5c' if any(s in m for s in('чорн','чавун','графіт','екран','теч','тренажер','bg','blk')) else '#dfe6ea' if any(s in m for s in('дзерк','скло')) else '#f0eeea'
            v.poly(o[ax],f,'#6b625b',.2)
        c.restoreState()
        x,y=ox,oy+hh*k+2.5*mm;c.setFillColor(H('#222222'));c.setFont('LB',9);c.drawString(x,y,t)
        A=0 if ax=='xz' else 1;fl=[];wl=[]
        for pf,lab in its:
            for q in groups(coll,pf):
                if not sel([q[0],q[1]]) and pf not in('LG 65','WCG','Concept2','Стійка для дисків'):
                    if q[1][A]<u0 or q[0][A]>u1:continue
                a_,b_=max(q[0][A],u0),min(q[1][A],u1)
                hi_=.88+z if pf=='IKEA BROR' else q[1][2];(fl if q[0][2]-z<.11 else wl).append((a_,b_,q[0][2]-z,hi_-z,lab,pf))
        fl.sort();cur=u0
        for a_,b_,lo,hi,lab,pf in fl:
            if a_-cur>.04:v.dim((cur,z),(a_,z),-.16,'A',sz=6.2)
            if b_<=cur:continue
            v.dim((max(a_,cur),z),(b_,z),-.16,'M',sz=6.2);cur=max(cur,b_)
        if fl and u1-cur>.04:v.dim((cur,z),(u1,z),-.16,'A',sz=6.2)
        v.dim((u0,z),(u1,z),-.34,'D',sz=6.6);v.dim((u1 if not mir else u0,z),(u1 if not mir else u0,z+hh),.14 if not mir else -.14,'D',sz=6.6,ax='v')
        for a_,b_,lo,hi,lab,pf in fl:v.txt((a_+b_)/2,z+min(hi*.5,hh*.6),f'{lab}\nh {cm(hi)}',6.2)
        for a_,b_,lo,hi,lab,pf in wl:
            v.txt((a_+b_)/2,z+(lo+hi)/2,f'{lab}\nниз {cm(lo)}, верх {cm(hi)}',6.2)
            v.dim((a_,z+hi),(b_,z+hi),.05,'M',sz=5.8);
            if a_-u0>.05:v.dim((u0,z+hi),(a_,z+hi),.05,'A',sz=5.8)
    if si==0:x0=222
    if len(part)%2:
        flow(['#Як читати','Кожен вид показано так, як ти бачиш стіну, стоячи обличчям до неї. Унизу ланцюжок уздовж підлоги: зелені числа це ширина предмета, оранжеві це відступи й проміжки. Для речей на стіні підписано висоту низу та верху від чистої підлоги.','Центр телевізора у вітальні та на 3 поверсі на висоті очей людини, яка сидить на дивані. У залі екран вище, бо на нього дивляться стоячи.'],222*mm,PH-(97+2*84-66)*mm,150*mm)
