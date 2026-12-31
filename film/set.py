import bpy,math,random,os,sys
from mathutils import Vector,Matrix,Euler
R=random.Random(11); SC='/home/claude/scan/'; TX='/home/claude/film/tx/'; tau=math.tau
bpy.ops.wm.read_factory_settings(use_empty=True); S=bpy.context.scene; COL=S.collection
lin=lambda h:tuple((lambda c:c/12.92 if c<=.04045 else ((c+.055)/1.055)**2.4)(int(h[i:i+2],16)/255) for i in(1,3,5))+(1,)
IM={}
def img(p,nc=False):
    if p not in IM:
        IM[p]=bpy.data.images.load(p)
        if nc: IM[p].colorspace_settings.name='Non-Color'
    return IM[p]
class N:                                                    # tiny node helper
    def __init__(s,name): s.m=bpy.data.materials.new(name); s.m.use_nodes=True; s.t=s.m.node_tree; s.b=s.t.nodes['Principled BSDF']; s.o=s.t.nodes['Material Output']
    def n(s,k,**a):
        x=s.t.nodes.new('ShaderNode'+k); I=a.pop('i',{}); [setattr(x,k2,v) for k2,v in a.items()]
        for q,v in I.items():
            if hasattr(v,'node'): s.t.links.new(v,x.inputs[q])
            else: x.inputs[q].default_value=v
        return x
    def l(s,a,b): s.t.links.new(a,b)
    def math(s,op,a,b=0,c=0): return s.n('Math',operation=op,i={0:a,1:b,2:c}).outputs[0]
    def ramp(s,f,a,b): return s.n('MapRange',i={'Value':f,'From Min':a,'From Max':b}).outputs[0]
    def mix(s,f,a,b,bt='MIX'):
        x=s.n('Mix',data_type='RGBA',blend_type=bt); 
        for q,v in((0,f),(6,a),(7,b)):
            if hasattr(v,'node'): s.l(v,x.inputs[q])
            else: x.inputs[q].default_value=v
        return x.outputs[2]
    def noise(s,v,sc,d=4,r=.55): return s.n('TexNoise',i={'Vector':v,'Scale':sc,'Detail':d,'Roughness':r}).outputs[0]
MM={}
def surf(name,tx,sc,col='#ffffff',k=1,rough=1,metal=0,age=0,peel=0,floor=0,bump=.35,wet=0,bev=.012,under='#8a857b'):
    if name in MM: return MM[name]
    g=N(name); P=g.n('NewGeometry').outputs['Position']; f=SC+tx+'/2k/'+tx.split('/')[1]; mp=g.n('Mapping',i={'Vector':P,'Scale':(1/sc,)*3}).outputs[0]
    d=g.n('TexImage',image=img(f+'_diff_2k.jpg'),projection='BOX',projection_blend=.15,i={'Vector':mp}).outputs[0]; r=g.n('TexImage',image=img(f+'_rough_2k.jpg',1),projection='BOX',projection_blend=.15,i={'Vector':mp}).outputs[0]
    gray=g.n('RGBToBW',i={0:d}).outputs[0]; mean=.35
    tinted=g.mix(k,lin(col),g.mix(1,lin(col),g.n('CombineColor',i={0:g.math('DIVIDE',gray,mean),1:g.math('DIVIDE',gray,mean),2:g.math('DIVIDE',gray,mean)}).outputs[0],'MULTIPLY')) if col!='#ffffff' else d
    big=g.noise(P,.55,5); c=g.mix(.55,tinted,g.mix(1,tinted,g.n('CombineColor',i={0:g.ramp(big,.2,.75),1:g.ramp(big,.2,.75),2:g.ramp(big,.2,.75)}).outputs[0],'MULTIPLY')); h=gray
    xyz=g.n('SeparateXYZ',i={0:P}).outputs; rg=r
    if peel:
        ps=g.noise(P,1.7,8,.62); m=g.ramp(ps,.60-peel*.08,.615-peel*.08); c=g.mix(m,c,g.mix(1,lin(under),g.n('CombineColor',i={0:g.math('DIVIDE',gray,mean),1:g.math('DIVIDE',gray,mean),2:g.math('DIVIDE',gray,mean)}).outputs[0],'MULTIPLY')); h=g.math('SUBTRACT',gray,g.math('MULTIPLY',m,.8))
    if age:
        st=g.noise(g.n('Mapping',i={'Vector':P,'Scale':(4.2,4.2,.22)}).outputs[0],1.6,5,.6); s1=g.ramp(st,.46,.72)
        if floor: fr=g.math('FRACT',g.math('DIVIDE',g.math('SUBTRACT',xyz[2],floor[1]),floor[0])); s1=g.math('MULTIPLY',s1,g.math('ADD',.35,g.math('MULTIPLY',fr,1.0)))
        c=g.mix(g.math('MULTIPLY',s1,.55*age),c,lin('#3a332b')); foot=g.math('MULTIPLY',g.ramp(g.math('ADD',xyz[2],g.math('MULTIPLY',big,-1.6)),.5,-1.1),.8*age); c=g.mix(foot,c,lin('#3a342b')); moss=g.math('MULTIPLY',g.ramp(g.noise(P,2.3,6),.55,.75),g.math('MULTIPLY',s1,.35*age)); c=g.mix(moss,c,lin('#2f3620'))
    rr=g.math('MULTIPLY',rg,rough); bstr=bump
    if wet:
        w=g.ramp(g.noise(g.n('Mapping',i={'Vector':P,'Scale':(.30,.75,1)}).outputs[0],1,5,.55),.50,.60); w2=g.ramp(g.noise(P,.35,3),.3,.7); damp=g.math('MULTIPLY',w2,.6)
        c=g.mix(g.math('MAXIMUM',g.math('MULTIPLY',w,.62*wet),g.math('MULTIPLY',damp,.5*wet)),c,lin('#0c0b0a')); rr=g.mix(g.math('MULTIPLY',w,wet),g.n('CombineColor',i={0:g.math('SUBTRACT',rr,g.math('MULTIPLY',damp,.35*wet)),1:0,2:0}).outputs[0],(.045,.045,.045,1)); rr=g.n('SeparateColor',i={0:rr}).outputs[0]; bs=g.math('MULTIPLY',g.math('SUBTRACT',1,g.math('MULTIPLY',w,.97*wet)),bump); bstr=bs
    B=g.n('Bump',i={'Height':h,'Distance':.02,'Strength':bstr}); 
    if bev: g.l(g.n('Bevel',samples=3,i={'Radius':bev}).outputs[0],B.inputs['Normal'])
    g.l(c,g.b.inputs['Base Color']); g.l(rr,g.b.inputs['Roughness']); g.l(B.outputs[0],g.b.inputs['Normal']); g.b.inputs['Metallic'].default_value=metal; MM[name]=g.m; return g.m
def flat(name,c,ro=.6,me=0,em=0,var=.25,bev=0,trans=0,coat=0):
    if name in MM: return MM[name]
    g=N(name); P=g.n('NewGeometry').outputs['Position']; col=g.mix(g.math('MULTIPLY',g.noise(P,3.5,6),var*1.6),lin(c),tuple(x*.35 for x in lin(c)[:3])+(1,)); g.l(col,g.b.inputs['Base Color']); g.b.inputs['Metallic'].default_value=me; g.l(g.math('ADD',ro-.1,g.math('MULTIPLY',g.noise(P,9,4),.2)),g.b.inputs['Roughness'])
    if em: g.b.inputs['Emission Color'].default_value=lin(c); g.b.inputs['Emission Strength'].default_value=em
    if trans: g.b.inputs['Transmission Weight'].default_value=trans
    if coat: g.b.inputs['Coat Weight'].default_value=coat
    if bev: g.l(g.n('Bevel',samples=3,i={'Radius':bev}).outputs[0],g.b.inputs['Normal'])
    MM[name]=g.m; return g.m
def cloth(name,c,tr=.45,pat=0):
    if name in MM: return MM[name]
    g=N(name); cc=lin(c); col=None
    if pat: P=g.n('TexCoord').outputs['UV']; w=g.n('TexWave',i={'Vector':P,'Scale':pat,'Distortion':0}).outputs[0]; col=g.mix(g.ramp(w,.45,.55),cc,tuple(min(1,x*2.2+.08) for x in cc[:3])+(1,)); g.l(col,g.b.inputs['Base Color'])
    else: g.b.inputs['Base Color'].default_value=cc
    g.b.inputs['Roughness'].default_value=.95; t=g.n('BsdfTranslucent',i={'Color':col or cc}); x=g.n('MixShader',i={0:tr}); g.l(g.b.outputs[0],x.inputs[1]); g.l(t.outputs[0],x.inputs[2]); g.l(x.outputs[0],g.o.inputs[0]); MM[name]=g.m; return g.m
def glass(name='glass',c='#c8cfc9',ro=.03):
    if name in MM: return MM[name]
    g=N(name); a=g.n('BsdfTransparent',i={'Color':lin(c)}); b=g.n('BsdfGlossy',i={'Roughness':ro}); x=g.n('MixShader',i={0:g.math('ADD',.06,g.n('Fresnel',i={0:1.45}).outputs[0])}); g.l(a.outputs[0],x.inputs[1]); g.l(b.outputs[0],x.inputs[2]); g.l(x.outputs[0],g.o.inputs[0]); MM[name]=g.m; return g.m
def pic(name,file,em=0,ro=.5,alpha=0,dirt=.35):
    if name in MM: return MM[name]
    g=N(name); t=g.n('TexImage',image=img(file)); P=g.n('NewGeometry').outputs['Position']; c=g.mix(g.math('MULTIPLY',g.noise(P,2.5,6),dirt),t.outputs[0],lin('#40372c')); g.l(c,g.b.inputs['Base Color']); g.b.inputs['Roughness'].default_value=ro
    if em: g.l(t.outputs[0],g.b.inputs['Emission Color']); g.b.inputs['Emission Strength'].default_value=em
    if alpha: g.l(t.outputs[1],g.b.inputs['Alpha'])
    MM[name]=g.m; return g.m
def glow(name,c,e):
    if name in MM: return MM[name]
    g=N(name); x=g.n('Emission',i={'Color':lin(c),'Strength':e}); g.l(x.outputs[0],g.o.inputs[0]); MM[name]=g.m; return g.m
# ---- geometry goes into one mesh per (group, material)
ACC={}; GR=['base']
def add(m,V,F,uv=None,smooth=False):
    a=ACC.setdefault((GR[0],m.name),([],[],[],[],m)); o=len(a[0]); a[0].extend(V); a[1].extend(tuple(i+o for i in f) for f in F); a[2].extend([smooth]*len(F)); a[3].extend(uv or [None]*sum(len(f) for f in F))
BF=[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)]
def box(m,x,y,z,w,d,h,rz=0,rx=0,ry=0):                     # centre x,y; base z
    E=Euler((rx,ry,rz)).to_matrix(); V=[E@Vector((i*w/2,j*d/2,k*h/2))+Vector((x,y,z+h/2)) for i in(-1,1) for j in(-1,1) for k in(-1,1)]; add(m,V,BF)
def quad(m,a,b,c,d): add(m,[Vector(p) for p in(a,b,c,d)],[(0,1,2,3)],[(0,0),(1,0),(1,1),(0,1)])
def tube(m,P,r,seg=7,cap=1):
    P=[Vector(p) for p in P]; V=[];F=[]
    for i,p in enumerate(P):
        d=(P[min(i+1,len(P)-1)]-P[max(i-1,0)]).normalized(); u=d.cross(Vector((0,0,1)) if abs(d.z)<.9 else Vector((1,0,0))).normalized(); w=d.cross(u); q=r[i] if isinstance(r,(list,tuple)) else r
        V+=[p+(u*math.cos(a)+w*math.sin(a))*q for a in(k/seg*tau for k in range(seg))]
    for i in range(len(P)-1):
        for k in range(seg): a=i*seg+k;b=i*seg+(k+1)%seg; F.append((a,b,b+seg,a+seg))
    if cap: F+=[tuple(range(seg))[::-1],tuple(range((len(P)-1)*seg,len(P)*seg))]
    add(m,V,F,smooth=True)
def lathe(m,prof,x,y,z,seg=20,s=1):
    k=len(prof);V=[Vector((p*math.cos(i/seg*tau)*s+x,p*math.sin(i/seg*tau)*s+y,h*s+z)) for i in range(seg) for p,h in prof]; F=[(i*k+j,(i+1)%seg*k+j,(i+1)%seg*k+j+1,i*k+j+1) for i in range(seg) for j in range(k-1)]; add(m,V,F,smooth=True)
def drape(m,x,y,z,w,h,ph=0,fold=9,amp=.05,ax=0,sag=.0,open_=1):   # hanging cloth from its top edge
    nx,ny=26,12;V=[];F=[];U=[]
    for j in range(ny+1):
        for i in range(nx+1):
            u=i/nx;v=j/ny; a=amp*(.35+v)*(math.sin(u*fold*tau/2+ph)+.4*math.sin(u*fold*2.7+ph*2+v*1.5)); X=(u-.5)*w*(1-.06*math.sin(v*3)); Z=-v*h-sag*4*u*(1-u)*(1-v)+.02*math.sin(u*7+ph)*v; V.append(Vector((x+X,y+a,z+Z)) if not ax else Vector((x+a,y+X,z+Z)))
    for j in range(ny):
        for i in range(nx): a=j*(nx+1)+i; F.append((a,a+1,a+nx+2,a+nx+1)); U+=[(i/nx,j/ny),((i+1)/nx,j/ny),((i+1)/nx,(j+1)/ny),(i/nx,(j+1)/ny)]
    add(m,V,F,U,True)
def flush():
    G={}
    for (g,n),(V,F,sm,U,m) in ACC.items():
        me=bpy.data.meshes.new(g+n); me.from_pydata([tuple(v) for v in V],[],F); me.materials.append(m); me.polygons.foreach_set('use_smooth',sm)
        if any(u is not None for u in U): l=me.uv_layers.new(); l.data.foreach_set('uv',[c for u in U for c in(u or(0,0))])
        o=bpy.data.objects.new(g+n,me); COL.objects.link(o); o['g']=g; G.setdefault(g,[]).append(o)
    ACC.clear(); return G
# ---- palette
def pal():
    W=lambda n,c,**k:surf(n,'concrete/clay_plaster',2.2,c,age=1,peel=1,**k)
    return dict(
    slab=surf('slab','concrete/concrete_slab_wall',2.6,'#8f8a80',age=.9,bev=.02), conc=surf('conc','concrete/concrete_slab_wall',3,'#7f7b74',age=.5,bev=.02), road=surf('road','concrete/concrete_floor_worn_001',1.7,'#3d3b39',rough=1.05,wet=1,bev=0,bump=.6), path=surf('path','stone/floor_tiles_06',2.1,'#7d7468',age=0,wet=.55,bev=0,bump=.6), kerb=surf('kerb','concrete/concrete_slab_wall',1.1,'#8b8579',wet=.3,bev=.03),
    wood=surf('wood','wood/dark_wood',1.0,'#6b4a33',rough=.9,bev=.006), woodg=surf('woodg','wood/dark_wood',1.0,'#3f5a4a',rough=.95,peel=.7,under='#6d5a45',bev=.006), iron=flat('iron','#231f1c',.55,.6,var=.5), rust=surf('rust','metal/rusty_metal_shutter',1.2,'#6b4a38',metal=.3,bev=0), shut=surf('shut','metal/worn_shutter',2.0,'#7c8a84',metal=.4,bev=0), shut2=surf('shut2','metal/painted_metal_shutter',2.0,'#75766a',metal=.3,bev=0),
    black=flat('black','#141312',.45,bev=.01), pvc=flat('pvc','#8d8f8a',.5), pvcb=flat('pvcb','#2c2a28',.5), white=flat('white','#d6d2c6',.4,bev=.008,var=.3), chrome=flat('chrome','#b9b6ae',.25,.9), glass=glass(), tank=flat('tank','#17181a',.42,var=.3), wire=flat('wire','#0e0d0c',.6), steel=flat('steel','#a7a49c',.28,.95), bark=surf('bark','concrete/clay_plaster',.7,'#4b3f34',bump=1,bev=0))
exec(open('/home/claude/film/build.py').read())
