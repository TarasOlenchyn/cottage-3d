import bpy,sys,math
from mathutils import Vector
a=sys.argv[1:];names=a[0].split(',');W=int(a[1]);S=int(a[2]);out=a[3]
bpy.ops.wm.open_mainfile(filepath=__import__('os').environ.get('BL','/home/user/w/out/cottage.blend'))
sc=bpy.context.scene;D=bpy.data
# name:(cam xyz(d), target, lens(mm on 36), aspect, sky, sun, exposure, mode)
Z2,Z3,ZB=3.05,6.10,-2.25
V={
'01_facade':((3.6,24.5,.6),(2.75,7.9,3.05),27,4/3,1.0,3.2,-.1,'ext'),
'02_facade_evening':((6.6,20.5,.2),(2.75,7.9,3.0),26,4/3,.05,0,2.4,'ext'),
'03_living_to_kitchen':((3.35,7.30,1.50),(3.35,1.4,1.12),19,16/10,8,0,1.6,'day'),
'04_kitchen':((2.35,3.45,1.50),(5.4,2.65,1.15),18,16/10,8,0,1.9,'day'),
'05_kitchen_evening':((2.35,1.40,1.55),(5.05,3.85,1.02),20,16/10,.012,0,2.5,'eve'),
'06_kitchen_detail':((3.75,2.45,1.42),(5.3,3.05,1.05),22,16/10,6,0,1.7,'day'),
'07_living_tv':((2.0,3.55,1.5),(4.6,6.6,1.0),17,16/10,3.5,0,1.2,'day'),
'08_living_evening':((4.35,3.70,1.62),(2.5,6.5,.85),18,16/10,.012,0,1.9,'eve'),
'09_hall':((1.35,3.55,1.5),(.85,6.9,1.2),18,4/5,2,0,1.6,'day'),
'10_bath1':((1.42,2.02,1.60),(.25,.55,1.0),15,4/5,.5,0,1.7,'day'),
'11_corridor2':((5.15,1.72,Z2+1.55),(2.0,1.0,Z2+1.15),19,4/5,2,0,1.7,'day'),
'12_kids':((3.98,3.75,Z2+1.60),(4.55,7.2,Z2+.95),16,16/10,3,0,1.0,'day'),
'13_kids_bunk':((3.95,7.15,Z2+1.60),(4.6,2.6,Z2+1.05),17,16/10,3,0,1.0,'day'),
'14_bath2':((1.42,2.03,Z2+1.60),(.35,.55,Z2+1.05),15,4/5,.5,0,1.7,'day'),
'15_master':((2.70,2.55,Z2+1.60),(.75,5.9,Z2+.95),17,16/10,3,0,1.2,'day'),
'16_master_evening':((2.55,6.45,Z2+1.60),(.55,3.0,Z2+1.0),18,16/10,.012,0,2.0,'eve'),
'17_wardrobe':((2.30,1.62,Z3+1.55),(.55,1.05,Z3+1.15),15,16/10,.3,0,1.6,'day'),
'20_lounge':((4.95,2.75,Z3+1.60),(1.0,6.0,Z3+.95),18,16/10,3.5,0,1.3,'day'),
'21_lounge_evening':((.75,6.9,Z3+1.60),(4.6,3.0,Z3+1.05),18,16/10,.012,0,2.1,'eve'),
'18_gym':((2.60,1.10,ZB+1.55),(3.95,6.0,ZB+.80),16,16/10,.8,0,1.25,'day'),
'18b_gym':((3.95,5.15,ZB+1.55),(3.80,1.0,ZB+.80),16,16/10,.8,0,1.25,'day'),
'34_gym_tv':((4.35,3.75,ZB+1.45),(4.62,.6,ZB+.90),20,16/10,.8,0,1.25,'day'),
'35_gym_strength':((4.70,3.70,ZB+1.50),(2.65,6.9,ZB+.95),19,16/10,.8,0,1.25,'day'),
'36_gym_weights':((3.20,3.10,ZB+1.45),(1.75,1.30,ZB+.72),21,16/10,.8,0,1.25,'day'),
'22_workshop':((3.3,3.4,ZB+1.55),(.4,6.0,ZB+.95),19,16/10,.8,0,.9,'day'),
'19_laundry':((1.30,1.87,ZB+1.5),(.55,.3,ZB+.85),14,16/10,.5,0,1.0,'day'),
'23_door_closed':((3.35,4.0,1.55),(4.75,1.0,1.22),20,4/5,8,0,2.0,'day'),
'24_door_open':((3.35,4.0,1.55),(4.75,1.0,1.22),20,4/5,8,0,2.0,'door'),
'A0_basement':((2.785,13.5,ZB+24),(2.785,3.95,ZB),76,5/6,.9,0,.6,'ax:Підвал'),
'A1_floor1':((2.785,13.5,24),(2.785,3.95,0),76,5/6,.9,0,.6,'ax:1 поверх'),
'A2_floor2':((2.785,13.5,Z2+24),(2.785,3.95,Z2),76,5/6,.9,0,.6,'ax:2 поверх'),
'A3_attic':((2.785,13.5,Z3+24),(2.785,3.95,Z3),76,5/6,.9,0,.6,'ax:Мансарда'),
'25_dining':((1.95,3.80,1.45),(3.15,1.75,1.12),23,16/10,8,0,1.8,'day'),
'26_oven_hob':((4.72,2.50,1.38),(4.12,4.15,.74),23,16/10,7,0,1.8,'day'),
'27_corridor3':((2.72,1.62,Z3+1.55),(5.0,2.35,Z3+1.12),17,16/10,2.5,0,1.5,'day'),
'28_entrance':((3.9,13.6,.55),(1.65,7.8,.18),29,16/10,1.0,3.2,-.1,'ext'),
'29_gutter':((4.6,13.6,5.2),(1.0,8.2,6.3),30,16/10,1.0,3.2,-.1,'ext'),
'41_kitchen_wall':((2.55,2.95,1.55),(5.35,1.62,1.22),17,16/10,8,0,1.9,'day'),
'30_basin1':((1.36,.78,1.50),(.66,2.08,1.02),18,4/5,.5,0,1.5,'day'),
'37_stairs1':((1.90,2.95,1.50),(3.35,.35,1.45),17,4/5,7,0,2.2,'day'),
'38_stone':((1.82,1.95,Z2+1.55),(3.75,.15,Z2+1.75),16,4/5,2,0,1.7,'day'),
'39_wood':((1.82,1.95,Z2+1.55),(3.75,.15,Z2+1.75),16,4/5,2,0,1.7,'wood'),
'40_stairs3':((5.25,1.72,Z3+1.60),(2.9,.35,Z3+.95),16,4/5,2.5,0,1.6,'day'),
'31_basin2':((1.42,.98,Z2+1.55),(.12,1.83,Z2+1.12),19,4/5,.5,0,1.5,'day'),
'32_hall_door':((1.25,6.78,1.5),(.85,2.6,1.25),19,4/5,2,0,1.6,'day'),
'33_desks':((3.95,6.75,Z2+1.35),(5.5,5.35,Z2+.92),22,16/10,3.5,0,1.0,'day'),
'dbg':((3.4,7.3,1.5),(3.4,1.5,1.2),18,16/10,.8,0,1.6,'day')}
sc.render.engine='CYCLES';cy=sc.cycles;cy.device='CPU';cy.samples=S;cy.use_adaptive_sampling=True;cy.adaptive_threshold=.02;cy.use_denoising=True;cy.denoiser='OPENIMAGEDENOISE'
cy.max_bounces=7;cy.diffuse_bounces=4;cy.glossy_bounces=4;cy.transparent_max_bounces=12;cy.transmission_bounces=4;cy.caustics_reflective=False;cy.caustics_refractive=False;cy.sample_clamp_indirect=6;cy.blur_glossy=.5
cy.use_light_tree=True;sc.render.use_persistent_data=False
sc.view_settings.view_transform='AgX';sc.view_settings.look='AgX - Medium High Contrast'
order=['Підвал','1 поверх','2 поверх','Мансарда']
cam=D.cameras.new('c');co=D.objects.new('c',cam);sc.collection.objects.link(co);sc.camera=co;cam.clip_start=.02
nt=sc.world.node_tree;bg=nt.nodes['Background']
hs=nt.nodes.new('ShaderNodeHueSaturation');hs.inputs['Saturation'].default_value=.6
src=bg.inputs[0].links[0].from_socket;nt.links.new(src,hs.inputs['Color'])
lp=nt.nodes.new('ShaderNodeLightPath');mx=nt.nodes.new('ShaderNodeMix');mx.data_type='RGBA'
nt.links.new(lp.outputs['Is Camera Ray'],mx.inputs['Factor']);nt.links.new(hs.outputs[0],mx.inputs[6]);nt.links.new(src,mx.inputs[7]);nt.links.new(mx.outputs[2],bg.inputs[0])
def plain(on):
    for l in list(mx.inputs[7].links):nt.links.remove(l)
    if on:mx.inputs[7].default_value=(.80,.79,.76,1)
    else:nt.links.new(src,mx.inputs[7])
sc.view_settings.use_white_balance=True
sun=D.objects['Сонце']
def portal(x0,x1,d,z0,z1):
    L=D.lights.new('p','AREA');L.shape='RECTANGLE';L.size=x1-x0;L.size_y=z1-z0;L.cycles.is_portal=True;o=D.objects.new('p',L);o.location=((x0+x1)/2,-d,(z0+z1)/2);o.rotation_euler=(-math.pi/2,0,0);sc.collection.objects.link(o);return o
P=[portal(3.26,5.41,8.0,.12,2.3),portal(3.24,5.4,8.0,Z2+.35,Z2+2.4),portal(.25,2.35,7.3,Z2+.1,Z2+2.42),portal(.52,2.27,8.0,Z3+.8,Z3+1.75),portal(3.53,5.28,8.0,Z3+.8,Z3+1.75)]
def wood():
    # варіант Б: той самий ламінат на стіні замість сланцю
    M=D.materials['Ламінат Quick-Step Impressive IM1854, 1380x190x8']
    for o in D.objects:
        if o.name.startswith('Акцентна стіна сходів'):
            o.data.materials[0]=M;uv=o.data.uv_layers[0].data
            for v in o.data.vertices:v.co.y=-.010
            for l in o.data.loops:c=o.data.vertices[l.vertex_index].co;uv[l.index].uv=(c.x/1.52,c.z/2.76)
for n in names:
    if V[n][-1]=='wood':wood()
    c,t,lens,asp,sky,sl,ex,mode=V[n]
    co.location=(c[0],-c[1],c[2]);v=Vector((t[0],-t[1],t[2]))-co.location;co.rotation_euler=v.to_track_quat('-Z','Y').to_euler()
    if not mode.startswith(('ax','ext')): # keep verticals straight: level camera + shift
        h=math.hypot(v.x,v.y);co.rotation_euler=Vector((v.x,v.y,0)).to_track_quat('-Z','Y').to_euler();cam.shift_y=(v.z/h)*lens/36*(1 if asp>=1 else 1);
    elif mode=='ext':
        h=math.hypot(v.x,v.y);co.rotation_euler=Vector((v.x,v.y,0)).to_track_quat('-Z','Y').to_euler();cam.shift_y=(v.z/h)*lens/36
    else:cam.shift_y=0
    cam.lens=lens;cam.sensor_fit='HORIZONTAL';cam.sensor_width=36
    if asp<1:cam.sensor_fit='VERTICAL';cam.sensor_height=36
    sc.render.resolution_x=W if asp>=1 else round(W*asp);sc.render.resolution_y=round(W/asp) if asp>=1 else W
    bg.inputs[1].default_value=sky;bg.inputs[0]
    sun.data.energy=sl;sc.view_settings.exposure=ex
    for k in D.collections:
        if k.name in order or k.name.endswith('стеля') or k.name in('Фасад і ділянка','Сусідні секції (умовно)'):
            hide=False
            if mode.startswith('ax'):
                f=mode[3:];hide=k.name!=f
            elif mode!='ext':
                hide=k.name.startswith('Сусідні')
            k.hide_render=hide
    D.collections['Вхід у підвал · відчинено'].hide_render=mode!='door';D.collections['Вхід у підвал · зачинено'].hide_render=mode=='door'
    for p in P:p.hide_render=mode.startswith(('ax','ext'))
    if mode.startswith('ax'):
        sun.data.energy=1.2
    plain(mode.startswith('ax'));sc.view_settings.white_balance_temperature=(6500 if mode[:2]=='ax' else 7600) if mode[:2] in('ax','ex') else (5900 if mode in('day','door','wood') else 4300)
    hs.inputs['Saturation'].default_value=.32 if mode=='ext' else .6
    # denser glazing of curtains etc untouched
    sc.render.image_settings.file_format='PNG';sc.render.filepath=f'{out}/{n}.png'
    bpy.ops.render.render(write_still=True);print('DONE',n,flush=True)
