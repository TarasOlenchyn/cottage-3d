import bpy,json
from scipy.spatial import ConvexHull
import numpy as np
bpy.ops.wm.open_mainfile(filepath='/home/user/w/out/cottage.blend')
co={}
def walk(c,top):
    for o in c.objects:co[o.name]=top if top else c.name
    for k in c.children:walk(k,k.name if not top else (top if not k.name.startswith('Вхід') else k.name))
for c in bpy.context.scene.collection.children:walk(c,c.name)
R=[];Ls=[]
def hull(p):
    p=np.round(np.asarray(p),4);a,b=p.min(0),p.max(0)
    if min(b-a)<.0008:return [list(map(float,a)),[float(b[0]),float(a[1])],list(map(float,b)),[float(a[0]),float(b[1])]]
    try:h=ConvexHull(p);return [[round(float(x),4) for x in p[i]] for i in h.vertices]
    except Exception:return [list(map(float,a)),list(map(float,b))]
for o in bpy.data.objects:
    if o.name not in co or 'трава' in o.name:continue
    if o.type=='MESH':
        n=len(o.data.vertices);v=np.empty(n*3);o.data.vertices.foreach_get('co',v);v=v.reshape(-1,3);M=np.array(o.matrix_world);v=v@M[:3,:3].T+M[:3,3];v[:,1]*=-1
        if n==0:continue
        R.append(dict(n=o.name,c=co[o.name],m=o.data.materials[0].name if o.data.materials and o.data.materials[0] else '',b=[[round(float(q),4) for q in v.min(0)],[round(float(q),4) for q in v.max(0)]],xy=hull(v[:,[0,1]]),xz=hull(v[:,[0,2]]),yz=hull(v[:,[1,2]])))
    elif o.type=='LIGHT':Ls.append(dict(n=o.name,c=co[o.name],p=[round(o.matrix_world.translation.x,3),round(-o.matrix_world.translation.y,3),round(o.matrix_world.translation.z,3)]))
json.dump(dict(o=R,l=Ls),open('/home/user/w/geo.json','w'),ensure_ascii=False)
print(len(R),len(Ls));
import collections
print(collections.Counter(r['c'] for r in R))
print(sorted({r['n'].split(' · ')[0] for r in R if 'умовн' not in r['c']}))
