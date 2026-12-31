import os,sys; os.environ['OPENCV_IO_ENABLE_OPENEXR']='1'
import cv2,numpy as np
def grade(x,ev=0,seed=0):                                 # AgX-like film curve
    x=np.maximum(x,0)*2**ev; b=x.copy()
    h,w=x.shape[:2]; acc=0; t=np.maximum(np.minimum(x,40)-1.2,0)                      # lens glow
    for s,k in((w/400,.10),(w/130,.06),(w/45,.035)): acc=acc+k*cv2.GaussianBlur(t,(0,0),s)
    x=x+acc; M=np.array([[.842479,.0784336,.0792237],[.0423282,.878468,.0791661],[.0423757,.0784336,.879142]],np.float32); r=x[...,::-1]@M.T; r=np.clip((np.log2(np.maximum(r,1e-10))+12.47393)/16.5,0,1); r2=r*r;r4=r2*r2
    v=15.5*r4*r2-40.14*r4*r+31.96*r4-6.868*r2*r+.4298*r2+.1191*r-.00232; l=(v*[.2126,.7152,.0722]).sum(-1,keepdims=True); v=np.clip(v,0,None)**1.16; v=l**1.16+1.32*(v-l**1.16)
    I=np.array([[1.196879,-.0980209,-.0990297],[-.0528969,1.1519031,-.0989612],[-.0529716,-.0980435,1.1510736]],np.float32); v=np.clip(v@I.T,0,1)
    return v[...,::-1]
def rd(p,fog=(1.0,.62,.42),k=.0042,g=.20):
    import OpenEXR; C={k:v for q in OpenEXR.File(p).parts for k,v in q.channels.items()}; c=[q for q in C if 'Combined' in q][0]; z=[q for q in C if q.split('.')[1:2]==['Depth'] or 'Depth' in q][0]; X=np.nan_to_num(np.asarray(C[c].pixels)[...,:3].astype(np.float32)); Z=np.asarray(C[z].pixels).astype(np.float32); Z=Z[...,0] if Z.ndim==3 else Z
    a=(1-np.exp(-np.minimum(Z,260)*k))[...,None]*np.where(Z>4000,.25,1)[...,None]; X=X*(1-a)+np.array(fog,np.float32)*g*a; return X[...,::-1]
if __name__=='__main__':
    x=rd(sys.argv[1]); cv2.imwrite(sys.argv[2],(grade(x,float(sys.argv[3]) if len(sys.argv)>3 else 0)*255).astype(np.uint8),[1,93])
