import bpy,bmesh,math,os
from mathutils import Matrix,Vector
bpy.ops.wm.read_factory_settings(use_empty=True)
T='/home/user/w/tex/'
MS=[Matrix.Identity(4)];COL=[None];NAME=['']
def col(n,parent=None):
    c=bpy.data.collections.get(n)
    if not c:
        c=bpy.data.collections.new(n);(parent or bpy.context.scene.collection).children.link(c)
    COL[0]=c;return c
class at:
    def __init__(s,name,x,d,z=0,rot=0): s.n=name;s.m=Matrix.Translation((x,-d,z))@Matrix.Rotation(math.radians(rot),4,'Z')
    def __enter__(s): MS.append(MS[-1]@s.m);NAME.append(s.n)
    def __exit__(s,*a): MS.pop();NAME.pop()
MATS={}
def mat(n,c=(.8,.8,.8),r=.5,m=0,tex=None,tile=1.,rot=0,bump=0,emit=0,tr=0,ior=1.45,coat=0,sheen=0,tint=None):
    if n in MATS:return MATS[n]
    M=bpy.data.materials.new(n);M.use_nodes=True;nt=M.node_tree;p=nt.nodes.get('Principled BSDF')
    p.inputs['Base Color'].default_value=(*c,1);p.inputs['Roughness'].default_value=r;p.inputs['Metallic'].default_value=m;p.inputs['IOR'].default_value=ior
    if coat:p.inputs['Coat Weight'].default_value=coat
    if sheen:p.inputs['Sheen Weight'].default_value=sheen
    if tr:p.inputs['Transmission Weight'].default_value=tr
    if emit:p.inputs['Emission Color'].default_value=(*c,1);p.inputs['Emission Strength'].default_value=emit
    M['tile']=tile if isinstance(tile,(int,float)) else 1.;M['tx']=float(tile[0] if isinstance(tile,tuple) else tile);M['ty']=float(tile[1] if isinstance(tile,tuple) else tile);M['rot']=float(rot)
    if tex:
        t=nt.nodes.new('ShaderNodeTexImage');t.image=bpy.data.images.load(T+tex,check_existing=True)
        if tint:
            mx=nt.nodes.new('ShaderNodeMix');mx.data_type='RGBA';mx.blend_type='MULTIPLY';mx.inputs['Factor'].default_value=1
            nt.links.new(t.outputs[0],mx.inputs[6]);mx.inputs[7].default_value=(*tint,1);nt.links.new(mx.outputs[2],p.inputs['Base Color'])
        else: nt.links.new(t.outputs[0],p.inputs['Base Color'])
        if bump:
            b=nt.nodes.new('ShaderNodeBump');b.inputs['Strength'].default_value=bump;b.inputs['Distance'].default_value=.002
            nt.links.new(t.outputs[0],b.inputs['Height']);nt.links.new(b.outputs[0],p.inputs['Normal'])
    M.diffuse_color=(*c,1);MATS[n]=M;return M
def noisebump(M,scale=300,s=.15,dist=.002):
    nt=M.node_tree;p=nt.nodes['Principled BSDF'];n=nt.nodes.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=scale
    tc=nt.nodes.new('ShaderNodeTexCoord');nt.links.new(tc.outputs['Object'],n.inputs[0])
    b=nt.nodes.new('ShaderNodeBump');b.inputs['Strength'].default_value=s;b.inputs['Distance'].default_value=dist
    nt.links.new(n.outputs[0],b.inputs['Height']);nt.links.new(b.outputs[0],p.inputs['Normal']);return M
def _obj(bm,n,M,smooth=False):
    uv=bm.loops.layers.uv.new('UVMap');r=math.radians(M['rot']) if M else 0
    bm.normal_update()
    for f in bm.faces:
        a=[abs(x) for x in f.normal];k=a.index(max(a));f.smooth=smooth
        for l in f.loops:
            c=l.vert.co;u,v=((c.y,c.z),(c.x,c.z),(c.x,c.y))[k]
            if r:u,v=u*math.cos(r)-v*math.sin(r),u*math.sin(r)+v*math.cos(r)
            l[uv].uv=(u/M['tx'],v/M['ty'])
    me=bpy.data.meshes.new(n);bm.to_mesh(me);bm.free()
    nm=(NAME[-1]+' · '+n) if NAME[-1] else n
    o=bpy.data.objects.new(nm,me);o.matrix_world=MS[-1];COL[0].objects.link(o)
    if M:me.materials.append(M)
    return o
def box(n,x0,x1,d0,d1,z0,z1,M,b=0,seg=2):
    """d = distance toward facade (−Y)"""
    if x1<x0:x0,x1=x1,x0
    bm=bmesh.new();bmesh.ops.create_cube(bm,size=1)
    for v in bm.verts:v.co=Vector(((x0+x1)/2+v.co.x*(x1-x0),-(d0+d1)/2+v.co.y*(d1-d0),(z0+z1)/2+v.co.z*(z1-z0)))
    if b:
        b=min(b,.49*min(x1-x0,abs(d1-d0),z1-z0));bmesh.ops.bevel(bm,geom=bm.edges[:],offset=b,segments=seg,profile=.5,affect='EDGES')
    o=_obj(bm,n,M,bool(b) and seg>2);return o
def cyl(n,x,d,z0,z1,r,M,r2=None,seg=40,axis='z',cap=True):
    """axis z: along z; axis 'x'/'d': z0..z1 is range on that axis, then (x,d) are the other two coords (d,z) or (x,z)"""
    bm=bmesh.new();bmesh.ops.create_cone(bm,cap_ends=cap,segments=seg,radius1=r,radius2=r if r2 is None else r2,depth=1)
    for v in bm.verts:
        a,bb,t=v.co.x,v.co.y,z0+(v.co.z+.5)*(z1-z0)
        v.co=Vector((x+a,-d+bb,t)) if axis=='z' else (Vector((t,-x+a,d+bb)) if axis=='x' else Vector((x+a,-t,d+bb)))
    bmesh.ops.recalc_face_normals(bm,faces=bm.faces[:])
    o=_obj(bm,n,M)
    for f in o.data.polygons:f.use_smooth=len(f.vertices)==4
    return o
def lathe(n,x,d,z,prof,M,seg=48):
    bm=bmesh.new();rings=[]
    for r,h in prof:rings.append([bm.verts.new((x+r*math.cos(2*math.pi*i/seg),-d+r*math.sin(2*math.pi*i/seg),z+h)) for i in range(seg)])
    for a,b in zip(rings,rings[1:]):
        for i in range(seg):bm.faces.new((a[i],a[(i+1)%seg],b[(i+1)%seg],b[i]))
    bmesh.ops.remove_doubles(bm,verts=bm.verts[:],dist=1e-5);bmesh.ops.recalc_face_normals(bm,faces=bm.faces[:])
    return _obj(bm,n,M,True)
from mathutils import noise as _N
def _fold(p,seed,amp=1.):
    """великі нерівності тканини + дрібні складки, м"""
    q=Vector((p.x+seed*7.3,p.y-seed*3.1,p.z+seed*1.7))
    big=_N.noise(q*3.2)*.008
    w=Vector((q.x*9+_N.noise(q*4)*2.2,q.y*4.5,q.z*7));f=(1-abs(_N.noise(w)*2))**3
    return amp*(big+f*.0055*(.5+.5*_N.noise(q*2.1)+.3))
_SD=[0]
def cush(n,x0,x1,d0,d1,z0,z1,M,e=.35,k=44,fold=1.):
    """подушка: наделіпсоїд зі складками тканини і кантом"""
    bm=bmesh.new();bmesh.ops.create_uvsphere(bm,u_segments=k*2,v_segments=k,radius=1);_SD[0]+=1
    s=lambda a,p:math.copysign(abs(a)**p,a)
    for v in bm.verts:
        c=v.co.normalized();ph=math.asin(max(-1,min(1,c.z)));th=math.atan2(c.y,c.x)
        X=s(math.cos(ph),.5)*s(math.cos(th),e);Y=s(math.cos(ph),.5)*s(math.sin(th),e);Z=s(math.sin(ph),.6)
        v.co=Vector(((x0+x1)/2+X*(x1-x0)/2,-(d0+d1)/2+Y*(d1-d0)/2,(z0+z1)/2+Z*(z1-z0)/2))
    bm.normal_update()
    if fold:
        for v,o in [(v,v.normal*_fold(v.co,_SD[0],fold)) for v in bm.verts]:v.co+=o
    return _obj(bm,n,M,True)
def pillow(n,w,h,t,M,k=48,piping=True):
    """декоративна подушка: тонкі краї, гострі кути, складки від кутів; площина XZ, центр у нулі"""
    bm=bmesh.new();_SD[0]+=1;sd=_SD[0];S=[]
    for side in(1,-1):
        g=[]
        for i in range(k+1):
            r=[]
            for j in range(k+1):
                u,v=2*i/k-1,2*j/k-1
                pu,pv=(1-.055*(1-v*v)),(1-.055*(1-u*u))
                x,z=u*w/2*pv*1.02,v*h/2*pu*1.02
                b=max(0,(1-u**4))**.55*max(0,(1-v**4))**.55
                p=Vector((x,0,z));y=t/2*b
                if 0<i<k and 0<j<k:
                    rad=(abs(u*v))**1.2;y+=_fold(p,sd+side*.4,1.1)*min(1,b*2)+rad*.006*math.sin(math.atan2(v,u)*14+sd)*b
                    z-=.012*b*(1-v)*.5
                r.append(bm.verts.new((x,side*y,z)))
            g.append(r)
        for i in range(k):
            for j in range(k):
                f=(g[i][j],g[i+1][j],g[i+1][j+1],g[i][j+1]);bm.faces.new(f if side<0 else f[::-1])
        S.append(g)
    bmesh.ops.remove_doubles(bm,verts=bm.verts[:],dist=1e-5);o=_obj(bm,n,M,True)
    return o
def duvet(n,x0,x1,d0,d1,z,drop,M,foot=True,amp=1.,k=.022,th=.05,under=None):
    """ковдра: лежить на матраці, краї звисають і хвилюються. z = верх матраца"""
    R=.05;_SD[0]+=1;sd=_SD[0]-(1 if under is not None else 0);q0=under or 0 # under: зсув від початку ковдри, щоб складки пледа збігалися з її складками
    W2=(x1-x0)/2;xc=(x0+x1)/2;L=d1-d0;arc=R*math.pi/2
    def path(s,half): # s від центра; повертає (зсув, спуск, частка звису)
        a=abs(s);sg=1 if s>=0 else -1
        if a<=half-R:return s,0,0
        if a<=half-R+arc:t=(a-half+R)/R;return sg*(half-R+R*math.sin(t)),R*(1-math.cos(t)),0
        e=a-(half-R+arc);return sg*half,R+e,e/max(drop,.01)
    su=W2-R+arc+drop-R;nu=int(2*su/k);sv=(L-R+arc+drop-R) if foot else L;nv=int(sv/k);g=[];bm=bmesh.new()
    for i in range(nu+1):
        r=[];s=-su+2*su*i/nu
        for j in range(nv+1):
            q=sv*j/nv;X,dz,hx=path(s,W2)
            if foot:Q,dz2,hv=path(q,L)
            else:Q,dz2,hv=q,0,0
            Z=max(dz,dz2) if not(hx and hv) else max(dz,dz2)
            puff=th*min(1,(1-abs(X)/W2)*7+.25)*min(1,j/2.5)*(1-max(hx,hv)*.7)
            p=Vector((X,-Q-q0,-Z));f=_fold(p*1.0,sd,2.3*amp);wav=.016*math.sin((q+q0)*21+3*_N.noise(Vector(((q+q0)*2,sd,0))))*hx+.014*math.sin(s*19+sd)*hv
            sx=(1 if X>0 else -1)
            out=.012
            v=Vector((xc+X+(sx*(out+wav+f) if dz>R*.6 else 0),-(d0+Q)-((out+wav+f) if dz2>R*.6 else 0),z-Z+(puff+f if max(dz,dz2)<R*.9 else puff*.2)))
            r.append(bm.verts.new(v))
        g.append(r)
    for i in range(nu):
        for j in range(nv):bm.faces.new((g[i][j],g[i][j+1],g[i+1][j+1],g[i+1][j]))
    o=_obj(bm,n,M,True);m=o.modifiers.new('товщина','SOLIDIFY');m.thickness=.012;m.offset=-1;return o
def vessel(n,x0,x1,d0,d1,z0,z1,rim,depth,M,b=.008,e=.35):
    """ванна/умивальник: корпус з отвором і плавною чашею, без швів"""
    N=96;hx,hd=(x1-x0)/2,(d1-d0)/2;cx,cd=(x0+x1)/2,(d0+d1)/2;bm=bmesh.new()
    def ring(ax,ay,p,z):
        r=[]
        for i in range(N):
            t=2*math.pi*i/N;c,s=math.cos(t),math.sin(t);q=(abs(c)**p+abs(s)**p)**(-1/p);r.append(bm.verts.new((cx+c*q*ax,-(cd)+s*q*ay,z)))
        return r
    rl,rr,rf,rb=rim
    ax,ay=hx-(rl+rr)/2,hd-(rf+rb)/2
    R=[ring(hx-b,hd-b,30,z0),ring(hx,hd,30,z0+b),ring(hx,hd,30,z1-b),ring(hx-b*.3,hd-b*.3,30,z1-b*.3),ring(hx-b,hd-b,30,z1)]
    sx,sd=(rl-rr)/2,(rf-rb)/2
    prof=[(1.0,0),(.992,-.004),(.985,-.012),(.965,-.25*depth),(.94,-.6*depth),(.88,-.86*depth),(.76,-.96*depth),(.5,-.99*depth),(.06,-depth)]
    for k_,(f,dz) in enumerate(prof):
        r=ring(ax*f,ay*f,5-1.8*k_/len(prof),z1+dz)
        for v in r:v.co.x+=sx;v.co.y-=sd
        R.append(r)
    for a,c in zip(R,R[1:]):
        for i in range(N):bm.faces.new((a[i],a[(i+1)%N],c[(i+1)%N],c[i]))
    bm.faces.new(R[-1]);bm.faces.new(R[0][::-1])
    o=_obj(bm,n,M,True)
    return o
def tube(n,pts,r,M,cyclic=False,smooth=True,res=8):
    """pts (x,d,z)"""
    cu=bpy.data.curves.new(n,'CURVE');cu.dimensions='3D';cu.bevel_depth=r;cu.bevel_resolution=4;cu.use_fill_caps=True;cu.resolution_u=res
    s=cu.splines.new('BEZIER' if smooth else 'POLY')
    if smooth:
        s.bezier_points.add(len(pts)-1)
        for p,q in zip(s.bezier_points,pts):p.co=(q[0],-q[1],q[2]);p.handle_left_type=p.handle_right_type='AUTO'
    else:
        s.points.add(len(pts)-1)
        for p,q in zip(s.points,pts):p.co=(q[0],-q[1],q[2],1)
    s.use_cyclic_u=cyclic
    o=bpy.data.objects.new('t',cu);bpy.context.scene.collection.objects.link(o)
    me=bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get()));bpy.data.objects.remove(o)
    bm=bmesh.new();bm.from_mesh(me);return _obj(bm,n,M,True)
def poly(n,pts,z0,z1,M,plane='xy'):
    """extruded polygon; plane xy: pts (x,d), extr z ; plane 'xz': pts (x,z), extr d z0..z1"""
    bm=bmesh.new()
    if plane=='xy':a=[bm.verts.new((p[0],-p[1],z0)) for p in pts];b=[bm.verts.new((p[0],-p[1],z1)) for p in pts]
    else:a=[bm.verts.new((p[0],-z0,p[1])) for p in pts];b=[bm.verts.new((p[0],-z1,p[1])) for p in pts]
    bm.faces.new(a);bm.faces.new(b[::-1]);k=len(pts)
    for i in range(k):bm.faces.new((a[i],a[(i+1)%k],b[(i+1)%k],b[i]))
    bmesh.ops.recalc_face_normals(bm,faces=bm.faces[:])
    bmesh.ops.triangulate(bm,faces=[f for f in bm.faces if len(f.verts)>4])
    return _obj(bm,n,M)
def wallx(n,x0,x1,d0,d1,z0,z1,M,op=()):
    xs=sorted({x0,x1,*[o[0] for o in op],*[o[1] for o in op]})
    for i,(a,b) in enumerate(zip(xs,xs[1:])):
        c=[o for o in op if o[0]<=a and o[1]>=b]
        if not c:box(f'{n}{i}',a,b,d0,d1,z0,z1,M);continue
        z=z0
        for o in sorted(c,key=lambda o:o[2]):
            if o[2]>z+1e-4:box(f'{n}{i}a',a,b,d0,d1,z,o[2],M)
            z=o[3]
        if z<z1-1e-4:box(f'{n}{i}b',a,b,d0,d1,z,z1,M)
def walld(n,x0,x1,d0,d1,z0,z1,M,op=()):
    ds=sorted({d0,d1,*[o[0] for o in op],*[o[1] for o in op]})
    for i,(a,b) in enumerate(zip(ds,ds[1:])):
        c=[o for o in op if o[0]<=a and o[1]>=b]
        if not c:box(f'{n}{i}',x0,x1,a,b,z0,z1,M);continue
        z=z0
        for o in sorted(c,key=lambda o:o[2]):
            if o[2]>z+1e-4:box(f'{n}{i}a',x0,x1,a,b,z,o[2],M)
            z=o[3]
        if z<z1-1e-4:box(f'{n}{i}b',x0,x1,a,b,z,z1,M)
_lib={}
def asset(name,x,d,z=0,rot=0,s=1.,label=None,sz=None):
    f=f'/home/user/w/dl/g/{name}.glb'
    if name not in _lib:
        b=set(bpy.data.objects);bpy.ops.import_scene.gltf(filepath=f);L=[]
        for o in set(bpy.data.objects)-b:
            if o.type=='MESH':L.append((o.data,o.matrix_world.copy(),o.name))
        for o in set(bpy.data.objects)-b:bpy.data.objects.remove(o)
        _lib[name]=L
    m=MS[-1]@Matrix.Translation((x,-d,z))@Matrix.Rotation(math.radians(rot),4,'Z')@Matrix.Diagonal((s,s,sz or s,1))
    R=[]
    for me,mw,nn in _lib[name]:
        o=bpy.data.objects.new('Декор (умовний) · '+(label or name)+' · '+nn,me);o.matrix_world=m@mw;COL[0].objects.link(o);R.append(o)
    return R
KL=1/683*4.0 # common photometric scale for every lamp: power = lumen*KL
LIGHTS=[]
def cct(k):return {2700:(1,.66,.36),3000:(1,.72,.45),4000:(1,.86,.72)}[k]
def light(n,kind,x,d,z,lm,k=3000,size=.1,rot=(0,0,0),spot=36,shape='DISK',sy=None,blend=.5):
    L=bpy.data.lights.new(n,kind);L.energy=lm*KL;L.color=cct(k)
    if kind=='AREA':
        L.shape=shape;L.size=size
        if sy:L.size_y=sy
    else:L.shadow_soft_size=size
    if kind=='SPOT':L.spot_size=math.radians(spot);L.spot_blend=blend;L.energy*=.7*2/(1-math.cos(math.radians(spot)/2)) # lamp lumens go into the cone
    o=bpy.data.objects.new((NAME[-1]+' · ' if NAME[-1] else '')+n+f' [{lm:.0f} лм, {k} K]',L)
    o.matrix_world=MS[-1]@Matrix.Translation((x,-d,z))@Matrix.Rotation(rot[2],4,'Z')@Matrix.Rotation(rot[1],4,'Y')@Matrix.Rotation(rot[0],4,'X')
    COL[0].objects.link(o);LIGHTS.append(o);return o
def aim(n,p,t,lm,k=3000,size=.03,spot=36,blend=.6):
    o=light(n,'SPOT',p[0],p[1],p[2],lm,k,size,spot=spot,blend=blend)
    v=Vector((t[0]-p[0],-(t[1]-p[1]),t[2]-p[2]));o.matrix_world=MS[-1]@Matrix.Translation((p[0],-p[1],p[2]))@v.to_track_quat('-Z','Y').to_matrix().to_4x4();return o
