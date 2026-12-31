# Renders only the far skyline and sky for one stage, with the near street as a holdout.
# Usage: python render.py stage=old w=1600 spp=48 pass=new|leaf out=/path.exr
import sys, os, math, random
A = dict(a.split('=', 1) for a in sys.argv[1:] if '=' in a)
src = open('/home/claude/film/set.py').read().replace("IM[p]=bpy.data.images.load(p)", "IM[p]=bpy.data.images.new(os.path.basename(p),8,8)")
exec(src)
exec(open('/home/claude/film/far/far.py').read())
STAGE = A.get('stage', 'old')
if STAGE in ('old', 'empty'): globals()['EMPTY'] = STAGE == 'empty'; old_building(); globals()['EMPTY'] = False
if STAGE == 'site': hoarding(); rubble(5200, 3); digger(4.6, 5.2, 2.75)
if STAGE == 'frame': frame(10, .6); hoarding('frame')
if STAGE == 'stall': frame(10, .4, True); hoarding('frame')
if STAGE in ('new', 'newdim'): tower(12, 1 if STAGE == 'new' else .4)
street(STAGE); neighbours(); far2(STAGE)
GR[0] = 'street'
tree(-7.6, -2.0, 8.6, 3.0, 3, 1500); tree(16.2, -2.1, 7.8, 2.7, 4, 1200); tree(-24, -2.0, 9.5, 3.4, 5, 1300); tree(31, -2, 9, 3.2, 6, 900)
GR[0] = 'leaf'; leaves()
GR[0] = 'street'
for x, rz, c in ((-4.2, 1.25, '#7c1d1a'), (-3.3, 1.32, '#2a2c2b'), (-2.45, 1.2, '#8f8d86'), (12.6, 1.3, '#1f3a33'), (13.5, 1.22, '#191919'), (-10.6, 1.3, '#5c5a55')): scooter(x, -2.15, rz, c)
tapri(9.35, -1.9); G = flush()
PASS = A.get('pass', 'new')
white = bpy.data.materials.new('W'); white.use_nodes = True; nt = white.node_tree; nt.nodes.clear(); e = nt.nodes.new('ShaderNodeEmission'); o = nt.nodes.new('ShaderNodeOutputMaterial'); nt.links.new(e.outputs[0], o.inputs[0])
for g, objs in G.items():
    for ob in objs:
        if g.startswith('far'):
            if PASS == 'leaf': ob.hide_render = True
        elif g == 'leaf':
            if PASS == 'new': ob.hide_render = True
            else: ob.data.materials.clear(); ob.data.materials.append(white)
        else:
            ob.is_holdout = True
if PASS == 'new':
    sky(grey=.75, st=.42, el=9) if STAGE == 'stall' else sky(el=3.4, st=1.2) if STAGE in ('site', 'frame') else sky()
cam = bpy.data.cameras.new('c'); co = bpy.data.objects.new('c', cam); COL.objects.link(co); S.camera = co
co.location = (13.5, -19.5, 1.68); co.rotation_euler = (math.pi/2, 0, math.radians(27)); cam.lens = 21; cam.shift_y = .20
if STAGE in ('frame', 'stall', 'new', 'newdim'): co.location = (17, -39, 1.7); co.rotation_euler = (math.pi/2, 0, math.radians(22)); cam.lens = 20; cam.shift_y = .265
cam.clip_end = 6000
S.render.engine = 'CYCLES'; c = S.cycles; c.samples = int(A.get('spp', 48)); c.use_adaptive_sampling = True; c.adaptive_threshold = .03; c.use_denoising = PASS == 'new'; c.denoiser = 'OPENIMAGEDENOISE'
c.max_bounces = 4; c.diffuse_bounces = 2; c.glossy_bounces = 2; c.transparent_max_bounces = 8; c.sample_clamp_indirect = 6; c.use_light_tree = True; c.device = 'CPU'
S.render.threads_mode = 'AUTO'
W = int(A.get('w', 1600)); S.render.resolution_x = W; S.render.resolution_y = int(W*9/16); S.render.resolution_percentage = 100
S.render.film_transparent = PASS == 'leaf'
S.view_layers[0].use_pass_z = True
im = S.render.image_settings
if hasattr(im, 'media_type'): im.media_type = 'MULTI_LAYER_IMAGE'
im.file_format = 'OPEN_EXR_MULTILAYER'; im.color_depth = '16'
if PASS == 'leaf':
    S.world = bpy.data.worlds.new('k'); c.samples = 6
S.render.filepath = A.get('out', '/home/claude/film/far/o/%s_%s.exr' % (STAGE, PASS))
import time; t0 = time.time(); bpy.ops.render.render(write_still=True); print('done', STAGE, PASS, round(time.time()-t0, 1), flush=True)
