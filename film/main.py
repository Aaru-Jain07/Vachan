import sys,time; A=dict(a.split('=') for a in sys.argv[1:] if '=' in a); exec(open('/home/claude/film/set.py').read())
STAGE=A.get('stage','old'); t0=time.time()
if STAGE in('old','empty'): globals()['EMPTY']=STAGE=='empty'; old_building(); globals()['EMPTY']=False
if STAGE=='site': hoarding(); rubble(5200,3); digger(4.6,5.2,2.75); box(P_['path'],CX,.0,0,.1,.1,.1)
if STAGE=='frame': frame(10,.6); hoarding('frame')
if STAGE=='stall': frame(10,.4,True); hoarding('frame')
if STAGE in('new','newdim'): tower(12,1 if STAGE=='new' else .4)
street(STAGE); neighbours(); far()
GR[0]='street'
tree(-7.6,-2.0,8.6,3.0,3,1500); tree(16.2,-2.1,7.8,2.7,4,1200); tree(-24,-2.0,9.5,3.4,5,1300); tree(31,-2,9,3.2,6,900)
GR[0]='leaf'; leaves()
GR[0]='street'
for x,rz,c in((-4.2,1.25,'#7c1d1a'),(-3.3,1.32,'#2a2c2b'),(-2.45,1.2,'#8f8d86'),(12.6,1.3,'#1f3a33'),(13.5,1.22,'#191919'),(-10.6,1.3,'#5c5a55')): scooter(x,-2.15,rz,c)
tapri(9.35 if 1 else 0,-1.9); G=flush(); print('built',time.time()-t0,sum(len(o.data.polygons) for o in COL.objects))
sky(grey=.75,st=.42,el=9) if STAGE=='stall' else sky(el=3.4,st=1.2) if STAGE in('site','frame') else sky()
cam=bpy.data.cameras.new('c'); co=bpy.data.objects.new('c',cam); COL.objects.link(co); S.camera=co; co.location=(13.5,-19.5,1.68); co.rotation_euler=(math.pi/2,0,math.radians(27)); cam.lens=21; cam.shift_y=.20; cam.dof.use_dof=False
if STAGE in('frame','stall','new','newdim'): co.location=(17,-39,1.7); co.rotation_euler=(math.pi/2,0,math.radians(22)); cam.lens=20; cam.shift_y=.265
S.render.engine='CYCLES'; c=S.cycles; c.samples=int(A.get('spp',48)); c.use_adaptive_sampling=True; c.adaptive_threshold=.03; c.use_denoising=True; c.denoiser='OPENIMAGEDENOISE'; c.max_bounces=6; c.diffuse_bounces=3; c.glossy_bounces=3; c.transparent_max_bounces=12; c.sample_clamp_indirect=6; c.use_light_tree=True; c.caustics_reflective=False
W=int(A.get('w',960)); S.render.resolution_x=W; S.render.resolution_y=int(W*9/16); S.render.use_persistent_data=True
S.view_layers[0].use_pass_z=True; S.render.image_settings.media_type='MULTI_LAYER_IMAGE' if hasattr(S.render.image_settings,'media_type') else 'IMAGE'; S.render.image_settings.file_format='OPEN_EXR_MULTILAYER'; S.render.image_settings.color_depth='16'
exec(open('/home/claude/film/cast.py').read()) if os.path.exists('/home/claude/film/cast.py') and A.get('cast','1')=='1' else None
if __name__=='__main__' and A.get('render','1')=='1': S.render.filepath='/home/claude/film/o/'+A.get('out','a')+'.exr'; bpy.ops.render.render(write_still=True); print('done',time.time()-t0)
