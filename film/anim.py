import sys; sys.argv=['x','w=1600','spp=64','render=0','stage=old']; __name__='anim'
exec(open('/home/claude/film/main.py').read()); import numpy as np; sys.path.insert(0,'/home/claude/film'); from dev import rd,grade; import cv2,subprocess,time
from bpy_extras.object_utils import world_to_camera_view as w2c
W,H=1600,900; r=S.render; F='/home/claude/film/o/'; hid=[]
for e,_ in MOV:
    for o in[e]+list(e.children_recursive): hid.append(o)
def shot(p,spp,box=None):
    c.samples=spp; r.use_border=bool(box); r.use_crop_to_border=bool(box)
    if box: r.border_min_x,r.border_max_x,r.border_min_y,r.border_max_y=box[0]/W,box[2]/W,1-box[3]/H,1-box[1]/H
    r.filepath=p; bpy.ops.render.render(write_still=True); return rd(p)
S.frame_set(0)
if not os.path.exists(F+'base.exr'):
    for o in hid: o.hide_render=True
    base=shot(F+'base.exr',36)
    for o in hid: o.hide_render=False
else: base=rd(F+'base.exr')
c.adaptive_threshold=.08; print('base ready',flush=True); D='/home/claude/film/fr/'; os.makedirs(D,exist_ok=True); lamps=[]
def boxes(f):
    B=[]
    for e,(l,w,h) in MOV:
        P=e.matrix_world.translation; 
        if P.z<-5: continue
        R3=max(l,w)/2+.15; pts=[]
        for sx in(-1,1):
            for sy in(-1,1):
                for z in((-.75 if P.y<-3 else -.35),h+.15): q=w2c(S,co,Vector((P.x+sx*(R3 if l>1.5 else .5),P.y+sy*(w/2+.2),P.z+z))); pts.append((q.x*W,(1-q.y)*H,q.z))
        if min(p[2] for p in pts)<.5: continue
        x0,x1,y0,y1=min(p[0] for p in pts),max(p[0] for p in pts),min(p[1] for p in pts),max(p[1] for p in pts)
        if x1<0 or x0>W or (x1-x0)<9: continue
        B.append([max(0,int(x0)-10),max(0,int(y0)-10),min(W,int(x1)+12),min(H,int(y1)+12)])
    ch=True
    while ch:
        ch=False
        for i in range(len(B)):
            for j in range(i+1,len(B)):
                a,b=B[i],B[j]; u=[min(a[0],b[0]),min(a[1],b[1]),max(a[2],b[2]),max(a[3],b[3])]; ar=lambda q:(q[2]-q[0])*(q[3]-q[1])
                if ar(u)<ar(a)+ar(b)+14000: B[i]=u; B.pop(j); ch=True; break
            if ch: break
    return [b for b in B if b[2]-b[0]>8 and b[3]-b[1]>8]
a0=int(os.environ.get('A','0')); st=int(os.environ.get('ST','1')); n=int(os.environ.get('N','192')); t1=time.time()
for f in range(a0,min(192,a0+n*st),st):
    if os.path.exists(D+'%03d.jpg'%f): continue
    S.frame_set(f); im=base.copy(); BB=boxes(f)
    for b in BB:
        p=shot(F+'c%d.exr'%a0,12,b); h,w=p.shape[:2]; y0,x0=b[1],b[0]; h=min(h,H-y0); w=min(w,W-x0); p=p[:h,:w]; m=np.ones((h,w),np.float32); e=8
        for k in range(e): v=(k+.5)/e; 
        yy,xx=np.mgrid[:h,:w]; d=np.minimum.reduce([np.where(x0>0,xx+.5,99),np.where(y0>0,yy+.5,99),np.where(x0+w<W,w-xx-.5,99),np.where(y0+h<H,h-yy-.5,99)]); m=np.clip(d/8,0,1).astype(np.float32)[...,None]; im[y0:y0+h,x0:x0+w]=im[y0:y0+h,x0:x0+w]*(1-m)+p*m
    cv2.imwrite(D+'%03d.jpg'%f,(grade(im,.3)*255).astype(np.uint8),[1,96]); print(f,len(BB),sum((b[2]-b[0])*(b[3]-b[1]) for b in BB)//1000,'kpx',round(time.time()-t1,1),flush=True)
