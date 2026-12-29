import sys;sys.path.insert(0,'/home/user/w')
from rooms import *
sc=bpy.context.scene
hd=bpy.data.images.load('/home/user/w/dl/hdri/park.exr');
wd=bpy.data.worlds.new('W');sc.world=wd;wd.use_nodes=True;nt=wd.node_tree
bg=nt.nodes['Background'];e=nt.nodes.new('ShaderNodeTexEnvironment');e.image=hd;mp=nt.nodes.new('ShaderNodeMapping');tc=nt.nodes.new('ShaderNodeTexCoord');nt.links.new(tc.outputs['Generated'],mp.inputs[0]);nt.links.new(mp.outputs[0],e.inputs[0]);nt.links.new(e.outputs[0],bg.inputs[0]);hd.pack()
su=bpy.data.lights.new('Сонце','SUN');su.angle=.02;so=bpy.data.objects.new('Сонце',su);sc.collection.objects.link(so);so.rotation_euler=(math.radians(56),0,math.radians(-14))
# window portals
bpy.ops.file.pack_all()
bpy.ops.wm.save_as_mainfile(filepath='/home/user/w/out/cottage.blend',compress=True)
print('OBJ',len(bpy.data.objects),'TRI',sum(len(o.data.polygons) for o in bpy.data.objects if o.type=='MESH'))
