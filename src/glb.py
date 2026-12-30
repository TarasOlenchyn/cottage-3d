import bpy,collections
bpy.ops.wm.open_mainfile(filepath='/home/user/w/out/cottage.blend')
D=bpy.data;S=bpy.context.scene
KEY={'Підвал':'F0','1 поверх':'F1','2 поверх':'F2','Мансарда':'F3','Фасад і ділянка':'EXT','Вхід у підвал · зачинено':'DOORC','Вхід у підвал · відчинено':'DOORO'}
print([(c.name,len(c.all_objects)) for c in D.collections])
def key(c):
    n=c.name
    if n in KEY:return KEY[n]
    if n.endswith('стеля'):
        for k,v in KEY.items():
            if n.startswith(k):return 'C'+v[1:]
    return None
for m in D.materials:
    if not m.use_nodes:continue
    p=m.node_tree.nodes.get('Principled BSDF')
    if not p:
        # glass etc: replace
        m.node_tree.nodes.clear();o=m.node_tree.nodes.new('ShaderNodeOutputMaterial');p=m.node_tree.nodes.new('ShaderNodeBsdfPrincipled');m.node_tree.links.new(p.outputs[0],o.inputs[0]);p.inputs['Base Color'].default_value=(.75,.82,.84,1);p.inputs['Alpha'].default_value=.22;p.inputs['Roughness'].default_value=.05;print('replaced',m.name);continue
    out=[n for n in m.node_tree.nodes if n.type=='OUTPUT_MATERIAL'][0]
    if not out.inputs[0].links or out.inputs[0].links[0].from_node!=p:
        m.node_tree.links.new(p.outputs[0],out.inputs[0]);p.inputs['Alpha'].default_value=.22;print('mixed',m.name)
    if p.inputs['Transmission Weight'].default_value>0:p.inputs['Transmission Weight'].default_value=0;p.inputs['Alpha'].default_value=.2
    for k in('Normal','Roughness','Metallic','Coat Weight','Sheen Weight','Emission Color'):
        for l in list(p.inputs[k].links):m.node_tree.links.remove(l)
    p.inputs['Coat Weight'].default_value=0;p.inputs['Sheen Weight'].default_value=0;p.inputs['IOR'].default_value=1.5
    if p.inputs['Emission Strength'].default_value>0:p.inputs['Emission Strength'].default_value=1
    L=p.inputs['Base Color'].links
    if L:
        f=L[0].from_node
        if f.type=='MIX' and f.blend_type=='MULTIPLY':
            i=f.inputs[7];c=i.default_value;i.default_value=[min(1,x) for x in c]
        elif f.type!='TEX_IMAGE':
            c=m.diffuse_color[:];m.node_tree.links.remove(L[0]);p.inputs['Base Color'].default_value=c;print('flat',m.name)
G=collections.defaultdict(list)
dg=bpy.context.evaluated_depsgraph_get()
for c in D.collections:
    k=key(c)
    if not k:continue
    for o in c.objects:
        if o.type not in('MESH','CURVE'):continue
        if 'трава' in o.name:continue
        n=o.name.split(' · ')[0]
        while len(n)>4 and n[-4]=='.' and n[-3:].isdigit():n=n[:-4]
        if k in('F2','F3') and o.data.materials and o.data.materials[0] and o.data.materials[0].name.startswith('Ламінат Quick-Step'):n='Підлога й стіна сходів, ламінат IM1854' # однаковий матеріал, оптимізатор зливає їх в одну сітку
        G[(k,n)].append(o)
new=bpy.data.scenes.new('glb');roots={}
for k in sorted({a for a,_ in G}):
    e=D.objects.new(k,None);new.collection.objects.link(e);roots[k]=e
import bmesh
for (k,n),obs in G.items():
    bm=bmesh.new();mats=[]
    for o in obs:
        me=bpy.data.meshes.new_from_object(o.evaluated_get(dg))
        if not me.polygons:continue
        me.transform(o.matrix_world)
        if o.matrix_world.determinant()<0:me.flip_normals()
        mp=[]
        for m in (me.materials[:] or [None]):
            if m not in mats:mats.append(m)
            mp.append(mats.index(m))
        for p in me.polygons:p.material_index=mp[min(p.material_index,len(mp)-1)]
        if me.uv_layers:me.uv_layers[0].name='UVMap'
        bm.from_mesh(me)
    if not bm.verts:continue
    me=D.meshes.new(n);bm.to_mesh(me);bm.free()
    for m in mats:me.materials.append(m)
    while len(me.uv_layers)>1:me.uv_layers.remove(me.uv_layers[-1])
    ob=D.objects.new(k+'|'+n,me);ob['n']=n;new.collection.objects.link(ob);ob.parent=roots[k]
print('groups',len(G))
bpy.context.window.scene=new
bpy.ops.export_scene.gltf(filepath='/home/user/w/out/cottage.glb',export_format='GLB',use_active_scene=True,export_extras=True,export_animations=False,export_yup=True,export_image_format='JPEG',export_jpeg_quality=80)
# далі стискання для сторінки (flatten/join вимкнено: інакше зникають вузли поверхів і не працюють кнопки «1 поверх», «2 поверх», назви предметів):
# npx @gltf-transform/cli@4.5.1 optimize out/cottage.glb site/cottage.glb --flatten false --join false --texture-compress webp --texture-size 1024 --compress meshopt
# site/model.js = 'window.COTTAGE_GLB="' + base64(site/cottage.glb) + '";'
