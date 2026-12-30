# панорами 360°: python pano.py кімнати ширина семпли тека
import bpy,sys,math,os,time
a=sys.argv[1:];W=int(a[1]);S=int(a[2]);out=a[3]
bpy.ops.wm.open_mainfile(filepath=os.environ.get('BL','/home/user/w/out/cottage.blend'))
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'pano_rooms.py')).read())
names=list(R) if a[0]=='all' else a[0].split(',')
sc=bpy.context.scene;D=bpy.data
sc.render.engine='CYCLES';cy=sc.cycles;cy.device='CPU';cy.samples=S;cy.use_adaptive_sampling=True;cy.adaptive_threshold=.03;cy.use_denoising=True;cy.denoiser='OPENIMAGEDENOISE';cy.denoising_input_passes='RGB_ALBEDO_NORMAL';cy.denoising_prefilter='ACCURATE'
cy.max_bounces=6;cy.diffuse_bounces=4;cy.glossy_bounces=3;cy.transparent_max_bounces=12;cy.transmission_bounces=4;cy.caustics_reflective=False;cy.caustics_refractive=False;cy.sample_clamp_indirect=6;cy.blur_glossy=.5
cy.use_light_tree=True;sc.render.use_persistent_data=True
sc.view_settings.view_transform='AgX';sc.view_settings.look='AgX - Medium High Contrast'
cam=D.cameras.new('c');co=D.objects.new('c',cam);sc.collection.objects.link(co);sc.camera=co;cam.clip_start=.05
cam.type='PANO'
try:cam.panorama_type='EQUIRECTANGULAR'
except Exception:cam.cycles.panorama_type='EQUIRECTANGULAR'
nt=sc.world.node_tree;bg=nt.nodes['Background'];src=bg.inputs[0].links[0].from_socket
hs=nt.nodes.new('ShaderNodeHueSaturation');nt.links.new(src,hs.inputs['Color'])
lp=nt.nodes.new('ShaderNodeLightPath');mx=nt.nodes.new('ShaderNodeMix');mx.data_type='RGBA'
nt.links.new(lp.outputs['Is Camera Ray'],mx.inputs['Factor']);nt.links.new(hs.outputs[0],mx.inputs[6]);nt.links.new(src,mx.inputs[7]);nt.links.new(mx.outputs[2],bg.inputs[0])
sc.view_settings.use_white_balance=True;sun=D.objects['Сонце']
def portal(x0,x1,d,z0,z1):
    L=D.lights.new('p','AREA');L.shape='RECTANGLE';L.size=x1-x0;L.size_y=z1-z0;L.cycles.is_portal=True;o=D.objects.new('p',L);o.location=((x0+x1)/2,-d,(z0+z1)/2);o.rotation_euler=(-math.pi/2,0,0);sc.collection.objects.link(o);return o
P=[portal(3.26,5.41,8.0,.12,2.3),portal(3.24,5.4,8.0,Z2+.35,Z2+2.4),portal(.25,2.35,7.3,Z2+.1,Z2+2.42),portal(.52,2.27,8.0,Z3+.8,Z3+1.75),portal(3.53,5.28,8.0,Z3+.8,Z3+1.75)]
sc.render.resolution_x=W;sc.render.resolution_y=W//2;sc.render.resolution_percentage=100
sc.render.image_settings.file_format='PNG'
B=os.environ.get('BORDER')
if B:
    b=[float(v) for v in B.split(',')];sc.render.use_border=True;sc.render.use_crop_to_border=True;sc.render.border_min_x,sc.render.border_max_x,sc.render.border_min_y,sc.render.border_max_y=b
for n in names:
    r=R[n];x,d,z=r['p'];ext=r.get('ext',False)
    co.location=(x,-d,z);co.rotation_euler=(math.pi/2,0,0)
    bg.inputs[1].default_value=r['sky'];sun.data.energy=3.2 if ext else 0;sc.view_settings.exposure=r['ex']
    for k in D.collections:
        if k.name.startswith('Сусідні'):k.hide_render=not ext
        elif k.name in('Підвал','1 поверх','2 поверх','Мансарда','Фасад і ділянка') or k.name.endswith('стеля'):k.hide_render=False
    D.collections['Вхід у підвал · відчинено'].hide_render=True;D.collections['Вхід у підвал · зачинено'].hide_render=False
    for p in P:p.hide_render=ext
    sc.view_settings.white_balance_temperature=7600 if ext else 5900;hs.inputs['Saturation'].default_value=.32 if ext else .6
    sc.render.filepath=f'{out}/{n}.png';t=time.time()
    bpy.ops.render.render(write_still=True);print('DONE',n,round(time.time()-t),flush=True)
