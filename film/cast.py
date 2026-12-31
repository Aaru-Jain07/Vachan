FPS=24; LOOP=192; OUT='/home/claude/va/out/'; S.render.fps=FPS; MOV=[]
def curves(a): return [f for l in a.layers for s in l.strips for b in s.channelbags for f in b.fcurves]
def load(n):
    have=set(bpy.data.objects); acts=set(bpy.data.actions); bpy.ops.import_scene.gltf(filepath=OUT+n+'.glb'); new=[o for o in bpy.data.objects if o not in have]
    for o in list(new):
        if o.name.startswith('Icosphere'): new.remove(o); bpy.data.objects.remove(o)
    return new,{a.name.split('.')[0]:a for a in bpy.data.actions if a not in acts}
def fix(o):
    for m in o.data.materials:
        b=m.node_tree.nodes.get('Principled BSDF'); k=m.name.split('.')[0]
        if not b: continue
        if k=='lamp': b.inputs['Emission Color'].default_value=lin('#ffe2b0'); b.inputs['Emission Strength'].default_value=26
        if k=='tail': b.inputs['Emission Color'].default_value=lin('#ff2010'); b.inputs['Emission Strength'].default_value=5
        if k=='paint': b.inputs['Coat Weight'].default_value=1; b.inputs['Roughness'].default_value=.3
        if k=='glass': b.inputs['Roughness'].default_value=.03; b.inputs['Base Color'].default_value=lin('#1b1d1c'); b.inputs['Alpha'].default_value=.55
def key(o,F):                                              # F: (frame, x, y, z, rz) straight lines between
    for f,x,y,z,r in F: o.location=(x,y,z); o.rotation_euler=(0,0,r); o.keyframe_insert('location',frame=f); o.keyframe_insert('rotation_euler',frame=f)
    for c in curves(o.animation_data.action): 
        for k in c.keyframe_points: k.interpolation='LINEAR'
def group(new,name):
    e=bpy.data.objects.new(name,None); COL.objects.link(e)
    for o in new:
        if o.parent is None: o.parent=e
    return e
def dup(e):
    M={}
    def cp(o,p):
        c=o.copy(); COL.objects.link(c); c.parent=p; M[o]=c; c.matrix_parent_inverse=o.matrix_parent_inverse.copy()
        for ch in o.children: cp(ch,c)
        return c
    r=cp(e,None); 
    for o,c in M.items():
        for md in c.modifiers:
            if md.type=='ARMATURE': md.object=M.get(md.object,md.object)
    r.animation_data_clear(); return r
CARS={}
def car_chain(n,y,d,v,off,tint=None,xs=(-150,60)):
    if n not in CARS:
        new,_=load(n); [fix(o) for o in new if o.type=='MESH']; CARS[n]=group(new,n); CARS[n].location=(0,0,-50); CARS[n]['src']=1
    gap=v*LOOP/FPS; x=xs[0]+off%gap
    while x<xs[1]:
        a,b=(x,x+gap) if d>0 else (x+gap,x)
        if max(a,b)>-70 and min(a,b)<30:
            e=dup(CARS[n]); e.name='V_'+n; key(e,[(-1,a-d*v/FPS,y,.02,0 if d>0 else math.pi),(LOOP+1,b+d*v/FPS,y,.02,0 if d>0 else math.pi)]); MOV.append((e,(4.2,1.9,1.9)))
            if tint:
                for o in e.children_recursive:
                    if o.type=='MESH':
                        for i,s_ in enumerate(o.material_slots):
                            if s_.material.name.split('.')[0]=='paint': t=s_.material.copy(); s_.link='OBJECT'; t.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=lin(tint); s_.material=t
            for o in e.children_recursive:
                if o.name.startswith('wheel') and o.parent==e or (o.name.startswith('wheel') and o.type=='EMPTY'):
                    o.rotation_mode='XYZ'; o.animation_data_clear(); o.rotation_euler=(0,0,0); o.keyframe_insert('rotation_euler',index=1,frame=0); o.rotation_euler[1]=gap/.285; o.keyframe_insert('rotation_euler',index=1,frame=LOOP); [setattr(k,'interpolation','LINEAR') for c in curves(o.animation_data.action) for k in c.keyframe_points]
        x+=gap
PPL={}
def person(n,clip,cyc=None):
    kk=n+clip
    if n not in PPL:
        new,acts=load(n); e=group(new,n); e.location=(0,0,-60); PPL[n]=(e,acts)
        for o in new:
            if o.type=='MESH':
                for m in o.data.materials:
                    b=m.node_tree.nodes.get('Principled BSDF'); 
                    if b: b.inputs['Roughness'].default_value=.75; b.inputs['Subsurface Weight'].default_value=.06 if 'head' in m.name else 0
    e,acts=PPL[n]; d=dup(e); arm=[o for o in d.children_recursive if o.type=='ARMATURE'][0]; a=acts[clip].copy(); a0,a1=a.frame_range; P=a1-a0; k=cyc or max(1,round(LOOP/P)); s=LOOP/k/P
    for c in curves(a):
        for q in c.keyframe_points: q.co.x=(q.co.x-a0)*s; q.handle_left.x=(q.handle_left.x-a0)*s; q.handle_right.x=(q.handle_right.x-a0)*s
        c.modifiers.new('CYCLES')
    arm.animation_data_create(); [arm.animation_data.nla_tracks.remove(t) for t in list(arm.animation_data.nla_tracks)]; arm.animation_data.action=a
    if a.slots: arm.animation_data.action_slot=a.slots[0]
    d.name='P_'+n; return d
hd=lambda dx,dy:math.atan2(dy,dx)+math.pi/2
def walk_chain(n,y,d,v,off,xs=(-40,26)):
    gap=v*LOOP/FPS; x=xs[0]+off%gap
    while x<xs[1]:
        a,b=(x,x+gap) if d>0 else (x+gap,x); e=person(n,'walk'); key(e,[(-1,a-d*v/FPS,y,.18,hd(d,0)),(LOOP+1,b+d*v/FPS,y,.18,hd(d,0))]); MOV.append((e,(.8,.8,1.85))); x+=gap
def stand(n,x,y,z,r,clip='idle',cyc=1): e=person(n,clip,cyc); key(e,[(0,x,y,z,r)]); MOV.append((e,(.9,.9,1.85)))
car_chain('taxi',-6.4,1,6.0,12); car_chain('auto',-6.3,1,6.0,47); car_chain('car',-10.6,-1,6.8,30,'#7d7f7c'); car_chain('auto',-10.4,-1,6.8,66)
walk_chain('lady',-1.35,1,1.28,5); walk_chain('kurta',-.95,-1,.85,3); walk_chain('uncle',-1.8,-1,1.3,9)
stand('kurti',10.6,-2.0,.18,2.4); stand('uncle',8.15,-2.05,.18,1.1); stand('aunty',CX-BW/2+BAY*.5,-.75,BASE+FH*2,-.2,'idle',2)
# the tempo at the door, two men loading it
t_,_=load('tempo'); [fix(o) for o in t_ if o.type=='MESH']; TM=group(t_,'tempo'); TM.location=(2.2,-4.15,.02); 
for m in bpy.data.materials:
    if m.name.split('.')[0]=='lamp': pass
def loader(n,ph):
    A_=(5.0,1.6);B_=(4.9,-1.0);C_=(1.9,-2.75);v=[A_,B_,C_,B_,A_]; seg=[math.dist(a,b) for a,b in zip(v,v[1:])]; tot=sum(seg)+0; T=[0]
    for s_ in seg: T.append(T[-1]+s_/tot*LOOP)
    for clip,lo,hi in(('walk',0,2),('free',2,4)):
        e=person(n,clip,round(LOOP/27)); F=[]
        for rep in(-1,0,1):
            for i in range(lo,hi): dx,dy=v[i+1][0]-v[i][0],v[i+1][1]-v[i][1]; r=hd(dx,dy); F+=[(T[i]+.01+rep*LOOP+ph,*v[i],.18,r),(T[i+1]-.01+rep*LOOP+ph,*v[i+1],.18,r)]
            F+=[(T[hi]+.02+rep*LOOP+ph,0,-0,-60,0),(T[lo]-.02+rep*LOOP+ph+(0 if lo else 0),0,0,-60,0)]
        key(e,sorted(F)); MOV.append((e,(1.1,1.1,1.85)))
        if clip=='free':
            for o in e.children_recursive:
                if o.name.startswith('carton'): bpy.data.objects.remove(o)
loader('mover1',0); loader('mover2',LOOP/2)
S.render.use_motion_blur=True; S.render.motion_blur_shutter=.45; S.frame_set(int(A.get('f',60)))
