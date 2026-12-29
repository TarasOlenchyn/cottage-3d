import bpy,os
bpy.ops.wm.open_mainfile(filepath='/home/user/w/out/cottage.blend')
for i in bpy.data.images:
    if 'park' in i.name:
        print(i.size[:]);i.scale(1024,512);i.pack()
for i in bpy.data.images:
    if ('otted' in i.name or 'Ottoman' in i.name) and i.size[0]>512:i.scale(512,512);i.pack()
for i in bpy.data.images:
    b=os.path.basename(i.filepath.replace('\\','/'))[:-4];j=f'/home/user/w/texj/{b}.jpg'
    if b and os.path.exists(j):
        i.unpack(method='REMOVE') if i.packed_file else 0;i.filepath=j;i.reload();i.pack()
    print(i.name,i.size[:],i.packed_file.size if i.packed_file else 0)
for i in bpy.data.images:
    if i.packed_file:i.filepath='//'+os.path.basename(i.filepath.replace('\\','/')) if i.filepath else ''
for o in bpy.data.objects:
    if o.type=='MESH' and o.data.name.startswith('сланець'):
        m=o.modifiers.new('d','DECIMATE');m.ratio=.12
        me=bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get()));o.modifiers.clear();old=o.data;nm=old.name;o.data=me;bpy.data.meshes.remove(old);me.name=nm
for i in bpy.data.images:
    if 'vase' in i.name and i.size[0]>512:i.scale(512,512);i.pack()
S=bpy.context.scene;src=open('/home/user/w/render.py').read();ns={}
s=src[src.index('Z2,Z3,ZB'):src.index("sc.render.engine")]
exec(s,ns);from mathutils import Vector
import math
S.render.engine='CYCLES';S.cycles.samples=64;S.cycles.use_denoising=True;S.view_settings.view_transform='AgX';S.render.resolution_x=1440;S.render.resolution_y=900
cc=bpy.data.collections.new('Камери');S.collection.children.link(cc)
for n,(c,t,lens,asp,sky,sl,ex,mode) in ns['V'].items():
    if n=='dbg' or mode=='eve':continue
    d=bpy.data.cameras.new(n);o=bpy.data.objects.new('Камера '+n,d);cc.objects.link(o);d.lens=lens;d.clip_start=.02
    o.location=(c[0],-c[1],c[2]);o.rotation_euler=(Vector((t[0],-t[1],t[2]))-o.location).to_track_quat('-Z','Y').to_euler()
    if n=='03_living_to_kitchen':S.camera=o
bpy.data.collections['Вхід у підвал · відчинено'].hide_render=True;bpy.data.collections['Вхід у підвал · відчинено'].hide_viewport=True
bpy.ops.wm.save_as_mainfile(filepath='/home/user/w/pub/cottage.blend',compress=True)
