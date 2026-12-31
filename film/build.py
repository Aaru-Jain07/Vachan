P_=pal(); g=globals(); g.update({k:v for k,v in P_.items()})
FH=3.15; BASE=3.5; NF=4; CX=4.6; BW=20.; X0=CX-BW/2; NB=5; BAY=BW/NB
CL=['#8c3531','#cfc8b6','#3f5a52','#b08a4c','#5f4458','#b9ad9b','#77805e','#a0604a','#ddd6c8','#4b3a40']
CLM=[cloth('cl%d'%i,c,.4,pat=(0,0,14,0,22)[i%5]) for i,c in enumerate(CL)]; CUR=[cloth('cu%d'%i,c,.55,pat=(0,12,0,18)[i%4]) for i,c in enumerate(['#b5653a','#c9b48a','#8e3f35','#7c8a5a','#d9c7a0','#a77f4a'])]
EMPTY=False
def room(x,z,w,h,d,lit,seed):                              # a real lived-in room behind the opening
    lit=None if EMPTY else lit; q=random.Random(seed); wc=q.choice(['#a7b59b','#cfb98e','#c9a79a','#d8cfb6','#9fb0a8']); m=flat('room'+wc,wc,.9,var=.15); y0=.32
    box(m,x,y0+d,z-.1,w+.5,.06,h+.5); box(m,x-w/2-.25,y0+d/2,z-.1,.05,d,h+.5); box(m,x+w/2+.25,y0+d/2,z-.1,.05,d,h+.5); box(flat('ceil','#cfcabd',.9),x,y0+d/2,z+h+.32,w+.5,d,.05)
    if q.random()<.7: box(flat('cup%d'%(seed%3),['#5b3f2c','#6f7a72','#7b4f35'][seed%3],.45,bev=.01),x+q.uniform(-.3,.3)*w,y0+d-.35,z-.6,1.1,.5,2.3)
    else: box(flat('fr','#8f1f1f',.3),x+.3*w,y0+d-.4,z-.6,.6,.6,2.1)
    box(pic('cal','/home/claude/film/tx/soc.png',dirt=.1),x-.25*w,y0+d-.06,z+h*.45,.5,.02,.35)
    if lit: tubeL=lit; e=glow('tl'+tubeL[0],tubeL[0],tubeL[1]); box(e,x+q.uniform(-.2,.2)*w,y0+d-.08,z+h*.86,1.15,.04,.04); box(e,x,y0+d*.5,z+h+.22,.16,.16,.05)
WARM=('#ffc37a',170); TUBE=('#f6edcf',120); DIM=('#ffa95c',80); LIT=[WARM,TUBE,WARM,DIM,None,TUBE,WARM]
def window(x,z,w=1.5,h=1.45,lit=None,seed=0,style=0,box_=True):
    q=random.Random(seed); room(x,z,w,h,2.6,lit,seed); fr=wood if style!=1 else woodg
    for sx in(-1,1): box(fr,x+sx*w/2,.10,z,.075,.12,h)
    for zz in(z,z+h-.07,z+h*.70): box(fr,x,.10,zz,w,.11,.065)
    box(fr,x,.10,z,.06,.10,h)
    for i in(-1,1):                                         # casements, some open outwards
        a=q.choice([0,0,0,1.1,1.9]) if style else 0; pw=w/2-.07
        if a:
            hx=x+i*w/2; ex=hx-i*pw*math.cos(a); ey=.04-pw*math.sin(a); M=((hx+ex)/2,(.04+ey)/2); rz=math.atan2(ey-.04,ex-hx)
            for off in(0,1): box(fr,hx+(ex-hx)*(.03+.94*off),.04+(ey-.04)*(.03+.94*off),z+.05,.05,.035,h*.65,rz)
            for t in range(9): box(fr,M[0],M[1],z+.09+t*h*.068,pw*.92,.012,.055,rz,0)
        else: quad(glass,(x+i*pw/2+i*.03-pw/2,.09,z+.05),(x+i*pw/2+i*.03+pw/2,.09,z+.05),(x+i*pw/2+i*.03+pw/2,.09,z+h*.7),(x+i*pw/2+i*.03-pw/2,.09,z+h*.7))
    if q.random()<(.12 if EMPTY else .85):
        c=CUR[q.randrange(len(CUR))]; a=q.uniform(.28,.62); drape(c,x-w/2+w*a/2,.34,z+h-.05,w*a,h*1.02,q.random()*6,int(8+a*10),.035); 
        if q.random()<.6: a=q.uniform(.15,.3); drape(c,x+w/2-w*a/2,.34,z+h-.05,w*a,h*1.02,q.random()*6,8,.035)
    if box_:                                                # rusted box grille with things kept in it
        D=.48 if q.random()<.6 else .1; m=iron if q.random()<.6 else rust; zz0=z-.06; H=h+.14
        for i in range(12): X=x-w/2-.04+i*(w+.08)/11; tube(m,[(X,-D,zz0),(X,-D,zz0+H)],.0075,5,0)
        for k in range(5): Z=zz0+k*H/4; box(m,x,-D,Z-.01,w+.1,.008,.026); [box(m,x+s*(w/2+.04),-D/2,Z-.01,.008,D,.026) for s in(-1,1)]
        if D>.3:
            for i in range(7): X=x-w/2+i*w/6; box(m,X,-D/2,zz0,.02,D,.008)
            for i in range(0 if EMPTY else q.randrange(1,5)): X=x+q.uniform(-.42,.42)*w; plant(X,-D*.55,zz0+.01,q.uniform(.7,1.2),q)
            if q.random()<.4: lathe(flat('bk%d'%q.randrange(3),q.choice(['#9c2c25','#2d6250','#c1b9a6']),.5),[(.0,0),(.11,0),(.14,.24),(.145,.25),(.13,.24),(.1,.02)],x+q.uniform(-.3,.3)*w,-D*.5,zz0+.01,16)
            box(P_['rust'],x,-D/2-.02,zz0+H,w+.2,D+.12,.012,0,-.12)
    # chajja with a drip lip, sill
    box(slab,x,-.30,z+h+.16,w+.5,.62,.075,0,-.05); box(slab,x,-.60,z+h+.115,w+.5,.03,.06); box(slab,x,-.03,z-.10,w+.24,.20,.07)
LEAF=[]
def plant(x,y,z,s,q):
    r=.10*s; lathe(flat('pot%d'%q.randrange(2),q.choice(['#8d4a2e','#7a3d28']),.85),[(0,0),(r*.7,0),(r,.17*s),(r*1.12,.17*s),(r*1.12,.20*s),(r*.9,.20*s),(r*.8,.15*s),(0,.15*s)],x,y,z,14)
    for i in range(q.randrange(5,10)): LEAF.append((x+q.uniform(-.05,.05),y+q.uniform(-.05,.05),z+.17*s,q.uniform(.28,.6)*s,q.uniform(0,tau),q.uniform(.1,.95),q.randrange(2)))
def ac(x,y,z,q):
    box(white,x,y-.17,z,.82,.30,.55); box(black,x-.13,y-.325,z+.05,.46,.012,.46)
    for i in range(11): box(white,x-.13,y-.335,z+.07+i*.042,.46,.012,.008)
    lathe  ; box(iron,x-.3,y-.17,z-.05,.03,.36,.05); box(iron,x+.3,y-.17,z-.05,.03,.36,.05); tube(pvcb,[(x+.4,y-.1,z+.2),(x+.52,y-.05,z+.25),(x+.55,y-.03,z+1.1),(x+.5,y+.05,z+1.5)],.018); tube(pvc,[(x+.35,y-.05,z+.02),(x+.36,y-.03,z-.5),(x+.33+q.uniform(-.1,.1),y-.03,z-1.4)],.009)
def wall_with_holes(m,x0,x1,z0,z1,holes,y0=0,t=.28):       # holes: (x,z,w,h)
    xs=sorted({x0,x1,*[h[0]-h[2]/2 for h in holes],*[h[0]+h[2]/2 for h in holes]}); zs=sorted({z0,z1,*[h[1] for h in holes],*[h[1]+h[3] for h in holes]})
    for a,b in zip(xs,xs[1:]):
        run=None
        for c,d in zip(zs,zs[1:]):
            mx,mz=(a+b)/2,(c+d)/2; hole=any(abs(mx-h[0])<h[2]/2 and h[1]<mz<h[1]+h[3] for h in holes)
            if not hole: box(m,mx,y0+t/2,c,b-a,t,d-c)
def balcony(x,z,w,lit,seed,q,person=False):
    D=1.15; box(slab,x,-D/2,z-.14,w,D,.14); box(slab,x,-D-.02,z-.18,w+.06,.06,.22)
    room(x,z,w-.5,2.3,2.6,lit,seed)
    for sx in(-1,1): box(wood,x+sx*(w/2-.28),.10,z,.08,.12,2.25)
    box(wood,x,.10,z+2.2,w-.5,.12,.08); [box(wood,x+o,.10,z,.06,.08,2.2) for o in(-.45,.45)]
    for a,b in((-.95,-.48),(.48,.95)): quad(glass,(x+a*(w/2-.3)/1,.1,z+.05),(x+b*(w/2-.3),.1,z+.05),(x+b*(w/2-.3),.1,z+2.15),(x+a*(w/2-.3),.1,z+2.15))
    c=CUR[q.randrange(6)]
    if not EMPTY: drape(c,x-w*.22,.36,z+2.2,w*.42,2.15,q.random()*6,16,.05)
    if not EMPTY: drape(c,x+w*.33,.36,z+2.2,w*.18,2.15,q.random()*6,8,.05)
    n=int(w/.115)
    for i in range(n+1): X=x-w/2+.03+i*(w-.06)/n; tube(iron,[(X,-D,z+.02),(X,-D,z+.95)],.007,5,0); 
    for i in range(1,8): [tube(iron,[(x+s*(w/2-.03),-D+i*D/8,z+.02),(x+s*(w/2-.03),-D+i*D/8,z+.95)],.007,5,0) for s in(-1,1)]
    for i in range(int(w/.5)): X=x-w/2+.27+i*.5; tube(iron,[(X+.11*math.cos(a/12*tau),-D,z+.5+.11*math.sin(a/12*tau)) for a in range(13)],.006,5,0)
    box(wood,x,-D,z+.95,w+.04,.075,.045); [box(iron,x,-D,z+k,w,.012,.03) for k in(.12,.82)]; [box(iron,x+s*(w/2-.03),-D/2,z+.95,.045,D,.035) for s in(-1,1)]
    for yy,on in((-D+.18,not EMPTY and q.random()<.8),(-D+.55,not EMPTY and q.random()<.5)):        # washing
        if not on: continue
        zz=z+2.35; tube(wire,[(x-w/2,yy,zz),(x,yy,zz-.05),(x+w/2,yy,zz)],.004,4,0); X=x-w/2+.15
        while X<x+w/2-.4:
            wd=q.uniform(.32,.95); hh=q.uniform(.5,1.25)
            if X+wd>x+w/2-.05: break
            if q.random()<.82: drape(CLM[q.randrange(10)],X+wd/2,yy,zz-.02,wd,hh,q.random()*6,3+wd*5,.035)
            X+=wd+q.uniform(.03,.14)
    for i in range(0 if EMPTY else q.randrange(2,6)): plant(x+q.uniform(-.42,.42)*w,-D+.18,z,q.uniform(.8,1.5),q)
    if q.random()<.6: box(P_['rust'],x,-D/2-.1,z+2.72,w+.2,D+.35,.015,0,-.1)
def pipe(x,z0,z1,m,r=.055):
    tube(m,[(x,-.10,z0),(x,-.10,z1)],r,10); z=z0+.4
    while z<z1: tube(m,[(x,-.10,z),(x,-.10,z+.12)],r*1.28,10); box(iron,x,-.05,z+.04,r*3,.1,.025); z+=3.05
def shop(x,w,kind,q):
    H=2.75; box(slab,x-w/2-.12,.05,0,.28,.4,3.0); box(slab,x+w/2+.12,.05,0,.28,.4,3.0); D=3.
    if kind in('shut','shut2'): box(P_[kind],x,.12,.02,w,.05,H); box(iron,x,.08,.02,w,.05,.1); lathe(chrome,[(0,0),(.03,0),(.03,.06),(0,.06)],x,.05,.12); return
    m=flat('sw'+kind,{'kirana':'#b9c2b0','med':'#dfe2da','tailor':'#c5ab86'}[kind],.8); box(m,x,D+.2,0,w+.3,.05,H); [box(m,x+s*(w/2+.02),D/2+.1,0,.04,D,H) for s in(-1,1)]; box(m,x,D/2,H-.05,w,D,.04); box(path,x,D/2,.0,w,D,.12); box(P_['shut'],x,.16,H-.3,w,.34,.32)
    e=glow('fl','#e9f0e6',26); [box(e,x+s*w*.22,1.0+s*.4,H-.16,1.15,.05,.045) for s in(-1,1)]; 
    if kind=='kirana':
        cols=['#b7241f','#d9a31e','#23693f','#e6dfcf','#7a2b6b','#cf6a1f','#2c4f63','#efe7d0','#8f1c1c','#d7c14b']
        for k in range(6):
            zz=.5+k*.38; box(P_['wood'],x,D-.05,zz,w,.35,.02); X=x-w/2+.06
            while X<x+w/2-.1: a=q.uniform(.07,.17); h=q.uniform(.14,.30); box(flat('pk%d'%q.randrange(10),cols[0],.35) if 0 else flat('pk'+(c:=q.choice(cols)),c,.35),X+a/2,D-.12,zz+.02,a*.92,.2,h); X+=a
            for s in(-1,1):
                Y=.5
                while Y<D-.3: a=q.uniform(.08,.18); h=q.uniform(.14,.30); box(flat('pk'+(c:=q.choice(cols)),c,.35),x+s*(w/2-.12),Y,zz+.02,.18,a*.9,h); Y+=a
        box(P_['wood'],x+.1,.55,0,w*.72,.55,.95); box(glass,x+.1,.5,.96,w*.7,.4,.02)
        for i in range(8): lathe(flat('jar%d'%(i%3),['#c98f3c','#a8432b','#d9c9a0'][i%3],.25),[(0,0),(.075,0),(.08,.18),(.05,.22),(0,.22)],x-.9+i*.24,.48,.97,14); lathe(flat('lid','#a01f1a',.4),[(0,0),(.055,0),(.055,.03),(0,.03)],x-.9+i*.24,.48,1.19,12)
        for i in range(5):
            sx=x-w/2+.25+i*.5; lathe(flat('sack','#a68f63',.95,bev=0),[(0,0),(.2,0),(.24,.2),(.22,.42),(.25,.5),(.2,.48),(0,.44)],sx,-.12,.18 if 0 else .17,16)
        for i in range(14): X=x-w/2+.15+i*(w-.3)/13; [box(flat('pk'+(c:=q.choice(cols)),c,.3),X,.0,H-.55-k*.13,.10,.012,.12,q.uniform(-.2,.2)) for k in range(q.randrange(2,6))]
    if kind=='med':
        for k in range(7):
            zz=.35+k*.34; box(P_['white'],x,D-.05,zz,w,.3,.018); X=x-w/2+.05
            while X<x+w/2-.1: a=q.uniform(.05,.12); h=q.uniform(.08,.22); box(flat('md'+(c:=q.choice(['#e6e8e2','#b9d0bd','#d8b9a8','#d9d4c0','#a94236','#6d8f7b'])),c,.35),X+a/2,D-.12,zz+.018,a*.9,.16,h); X+=a
        box(P_['white'],x,.5,0,w*.8,.5,.95); quad(glass,(x-w*.4,.24,.2),(x+w*.4,.24,.2),(x+w*.4,.24,.95),(x-w*.4,.24,.95))
    if kind=='tailor':
        for i in range(9): drape(CLM[q.randrange(10)],x-w/2+.3+i*.27,D-.2,2.0,.5,1.1,i,5,.04)
        box(P_['wood'],x-.3,.9,0,1.3,.6,.75); box(black,x-.4,.85,.76,.42,.16,.08); box(black,x-.25,.85,.82,.1,.12,.24)
def sign(name,x,z,w,h,y=-.35,em=.0,tilt=-.10):
    m=pic('sg_'+name,TX+name+'.png',em=em); a=math.sin(tilt)*h; quad(m,(x-w/2,y,z),(x+w/2,y,z),(x+w/2,y+a,z+h*math.cos(tilt)),(x-w/2,y+a,z+h*math.cos(tilt))); box(iron,x,y+.03,z-.02,w+.05,.04,.04); box(iron,x,y+a+.03,z+h-.02,w+.05,.04,.04); [box(iron,x+s*w/2,y+.03+a/2,z,.04,.05,h) for s in(-1,1)]
def block(wallc,x0,nb,bay,nf,y=0,seed=1,litp=.6,shops=None,full=True):
    pass
def facade(wallm,cx,nb,bay,nf,seed,lit=.7,shops=None,base=3.5,every=2,top=True,stair=None):
    q=random.Random(seed); bw=nb*bay; x0=cx-bw/2; xs=[x0+bay*(i+.5) for i in range(nb)]
    for f in range(nf):
        z=base+f*FH; holes=[]
        for i,x in enumerate(xs):
            L=q.choice(LIT) if q.random()<lit else None; sd=seed*1000+f*37+i
            if (i+f)%every==0 or (every==2 and i==1): 
                w=bay-.75; holes.append((x,z,w-.5,2.3)); balcony(x,z,w,L,sd,q)
            else:
                holes+=[(x-.82,z+.85,1.35,1.4),(x+.82,z+.85,1.35,1.4)] if bay>3.4 else [(x,z+.85,1.5,1.4)]
                for hx,hz,hw,hh in holes[-(2 if bay>3.4 else 1):]: window(hx,hz,hw,hh,L if q.random()<.85 else None,sd*3+int(hx*7),style=q.randrange(2))
                if q.random()<.55: ac(x+q.choice((-1,1))*q.uniform(.2,.9),0,z+.05,q)
        wall_with_holes(wallm,x0,x0+bw,z,z+FH,holes); box(slab,cx,-.05,z-.12,bw+.1,.18,.16)
    for s in(-1,1): box(wallm,cx+s*(bw/2+.02),6,0,.25,12,base+nf*FH)
    box(slab,cx,6,base+nf*FH,bw+.5,12.5,.18); box(wallm,cx,-.12,base+nf*FH+.18,bw+.4,.16,.95); box(slab,cx,-.12,base+nf*FH+1.13,bw+.5,.3,.09)
    for x in [x0+bay*k+q.uniform(-.1,.1) for k in range(1,nb)]+[x0+.15]:
        pipe(x+.12,0,base+nf*FH,pvc if q.random()<.4 else pvcb,.052); 
        if q.random()<.6: pipe(x-.06,0,base+nf*FH,P_['rust'],.026)
        for f in range(nf): tube(pvc,[(x+.12,-.1,base+f*FH+.25),(x+q.choice((-1,1))*.8,-.08,base+f*FH+.42)],.028,7)
    zt=base+nf*FH+.18
    if top:
        box(wallm,cx+bw*.1,5,zt,4,4,2.6); box(slab,cx+bw*.1,5,zt+2.6,4.6,4.6,.12)
        for k in range(3): X=cx-bw*.33+k*1.9; prof=[(0,0),(.68,0),(.72,.05)]+[(.71+.02*(j%2),.12+j*.075) for j in range(17)]+[(.68,1.42),(.4,1.58),(.23,1.62),(.23,1.72),(0,1.73)]; lathe(tank,prof,X,1.6+k%2*.4,zt+.6,26); box(slab,X,1.6,zt,1.5,1.5,.6)
        for k in range(3): X=cx+bw*(.28+.07*k); tube(iron,[(X,1,zt),(X,1,zt+2.9)],.018,5); [tube(iron,[(X-.5+.05*j,1,zt+2.1+j*.13),(X+.5-.05*j,1,zt+2.1+j*.13)],.007,4) for j in range(6)]
        for k in range(2): X=cx-bw*.05+k*3; lathe(P_['white'],[(0,0),(.12,.01),(.25,.045),(.36,.10)],X,.4,zt+1.0,18)
    for k in range(5):                                       # loose cables down the front
        x=x0+q.uniform(.1,.95)*bw; P=[(x+.25*math.sin(j*.9+k),-.14-.03*math.sin(j*2.1),base+nf*FH-j*1.15) for j in range(int((nf*FH+1)/1.15))]; tube(wire,P,.008,4,0)
def old_building():
    GR[0]='old'; ochre=surf('ochre','concrete/clay_plaster',2.1,'#d9c294',age=1,peel=1,floor=(FH,BASE),bump=.45); facade(ochre,CX,NB,BAY,NF,3,.95)
    q=random.Random(5); xs=[X0+BAY*(i+.5) for i in range(NB)]
    for i,k in enumerate(['kirana','shut','ENT','med','tailor']):
        x=xs[i]
        if k=='ENT':
            box(ochre,x-1.55,.1,0,.9,.4,3.4); box(ochre,x+1.55,.1,0,.9,.4,3.4); box(ochre,x,.1,2.75,2.3,.4,.7); d=flat('lob','#9a9a80',.8); box(d,x,5,0,3,.05,3); [box(d,x+s*1.2,2.5,0,.05,5,3) for s in(-1,1)]; box(d,x,2.5,2.95,3,5,.05); box(path,x,2.5,.02,2.4,5,.14); box(glow('lobl'+str(EMPTY),'#f2eedb',0 if EMPTY else 50),x,2.2,2.85,.9,.05,.05)
            for j in range(6): box(slab,x+.35,3.3+j*.27,.14+j*.16,1.5,.29,.16)
            for j in range(10): box(iron if j%2 else P_['rust'],x-1.0+(j%2)*.21,.35,1.0+(j//2)*.36,.19,.14,.3)
            for s in(-1,1):
                for j in range(9): a=s*(.3); tube(iron,[(x+s*1.08-s*.02*j,-.1-.11*j,.1),(x+s*1.08-s*.02*j,-.1-.11*j,2.2)],.011,6)
                for zz in(.3,1.2,2.1): tube(iron,[(x+s*1.08,-.1,zz),(x+s*.9,-1.0,zz)],.015,6)
            sign('soc',x,2.80,2.2,.47,-.14,0,0)
        else: shop(x,3.35,'shut' if EMPTY else k,q); box(ochre,x-1.85,.1,0,.32,.4,3.4); box(ochre,x+1.85,.1,0,.32,.4,3.4)
        if k in('kirana','med','tailor'): sign(k,x,2.78,3.3,.70,-.42,0 if EMPTY else .4 if k!='tailor' else .25)
        if k!='ENT':
            c=[cloth('aw0','#3e5a78',.3,16),cloth('aw1','#8a3a2a',.3,0),None,cloth('aw2','#2d5a42',.3,18),cloth('aw3','#b98f2e',.3,14)][i]; n=16
            if k!='shut' and not EMPTY: V=[Vector((x-1.75+3.5*a/n,-.25-1.35*b/6,2.76-.50*b/6-.05*math.sin(b/6*3.1)+.018*math.sin(a*1.9))) for b in range(7) for a in range(n+1)]; F=[(b*(n+1)+a,b*(n+1)+a+1,(b+1)*(n+1)+a+1,(b+1)*(n+1)+a) for b in range(6) for a in range(n)]; add(c,V,F,[(0,0)]*0 or [(((v%(n+1))/n),(v//(n+1))/6) for f in F for v in f],True); [tube(iron,[(x+s*1.7,-1.58,2.24),(x+s*1.7,-.1,2.2)],.012,5) for s in(-1,1)]
    box(slab,CX,-.05,3.38,BW+.1,.35,.14)
def tree(x,y,h,r,seed,leaves=900):
    q=random.Random(seed); T=[(x,y,0),(x+.06,y,h*.15),(x-.05,y+.05,h*.3),(x+.1,y,h*.44)]; tube(bark,T,[.24,.19,.17,.15],12); tips=[]
    for i in range(9):
        a=i*tau/9*1.0+q.uniform(-.3,.3); el=q.uniform(.25,1.1); L=r*q.uniform(.75,1.05); b=Vector(T[-1])-Vector((0,0,q.uniform(0,.12)*h)); P=[b]
        for k in range(1,6): P.append(b+Vector((math.cos(a)*math.cos(el)*L*k/5,math.sin(a)*math.cos(el)*L*k/5,math.sin(el)*L*k/5+.12*math.sin(k)))+Vector((q.uniform(-.12,.12),)*3)*k*.4)
        tube(bark,P,[.11,.085,.06,.045,.03,.015],7); 
        for k in range(2,6):
            for j in range(3): d=Vector((q.gauss(0,1),q.gauss(0,1),q.gauss(.2,.8))).normalized()*q.uniform(.5,1.2)*r*.3; e=P[k]+d; tube(bark,[P[k],P[k]+d*.5+Vector((0,0,.05)),e],[.022,.014,.006],5,0); tips+=[P[k]+d*.6,e]
    for i in range(leaves): t=tips[q.randrange(len(tips))]; o=Vector((q.gauss(0,.26),q.gauss(0,.26),q.gauss(0,.22)))*r*.42; LEAF.append((t.x+o.x,t.y+o.y,t.z+o.z,q.uniform(.45,.95),q.uniform(0,tau),q.uniform(.5,2.4),1 if seed%2 else 0))
def leaves(name='leaves'):
    for k in(0,1):
        L=[l for l in LEAF if l[6]==k]
        if not L: continue
        f=TX+['leaf_mango','leaf_neem'][k]+'.png'; g=N('leaf%d'%k); t=g.n('TexImage',image=img(f)); P=g.n('NewGeometry').outputs['Position']; c=g.mix(.55,g.mix(g.noise(P,1.3,3),lin('#3f5a26'),lin('#7d8a3c')),t.outputs[0],'MULTIPLY'); c=g.mix(.5,t.outputs[0],c); d=g.n('BsdfDiffuse',i={'Color':c}); tr=g.n('BsdfTranslucent',i={'Color':c}); a=g.n('MixShader',i={0:.45}); g.l(d.outputs[0],a.inputs[1]); g.l(tr.outputs[0],a.inputs[2]); gl=g.n('BsdfGlossy',i={'Roughness':.35}); b=g.n('MixShader',i={0:.05}); g.l(a.outputs[0],b.inputs[1]); g.l(gl.outputs[0],b.inputs[2]); tt=g.n('BsdfTransparent'); z=g.n('MixShader'); g.l(g.math('GREATER_THAN',t.outputs[1],.45),z.inputs[0]); g.l(tt.outputs[0],z.inputs[1]); g.l(b.outputs[0],z.inputs[2]); g.l(z.outputs[0],g.o.inputs[0])
        for x,y,zz,s,yaw,tl,_ in L:
            M=Matrix.Translation((x,y,zz))@Euler((0,0,yaw)).to_matrix().to_4x4()@Euler((tl,0,0)).to_matrix().to_4x4(); add(g.m,[M@Vector(p)*1 for p in((-s/2,0,0),(s/2,0,0),(s/2,0.06*s,s*.55),(-s/2,.06*s,s*.55),(s/2,-.03*s,s),(-s/2,-.03*s,s))],[(0,1,2,3),(3,2,4,5)],[(0,0),(1,0),(1,.55),(0,.55),(0,.55),(1,.55),(1,1),(0,1)],True)
    LEAF.clear()
def scooter(x,y,rz,col):
    g0=GR[0]; M=Matrix.Translation((x,y,.17))@Matrix.Rotation(rz,4,'Z')@Matrix.Rotation(.12,4,'X'); before={k:len(v[0]) for k,v in ACC.items()}
    b=flat('sc'+col,col,.22,coat=1,bev=.02,var=.12); rb=flat('rub','#121212',.8)
    for wx in(-.62,.62): tube(rb,[(wx+.215*math.cos(a/20*tau),0,.215+.215*math.sin(a/20*tau)) for a in range(21)],.05,8,0); lathe(steel,[(0,-.03),(.12,-.03),(.12,.03),(0,.03)],0,0,0,3) if 0 else box(steel,wx,0,.115,.20,.07,.20,0,0,.78)
    def loft(m,Q):                                           # body: rounded sections (x, halfwidth, z0, z1)
        V=[];F=[];n=16
        for x_,w,z0,z1 in Q:
            for k in range(n): a=k/n*tau; c,s_=math.cos(a),math.sin(a); V.append(Vector((x_,math.copysign(abs(c)**.6,c)*w,(z0+z1)/2+math.copysign(abs(s_)**.7,s_)*(z1-z0)/2)))
        for i in range(len(Q)-1):
            for k in range(n): a_=i*n+k; b_=i*n+(k+1)%n; F.append((a_,b_,b_+n,a_+n))
        F+=[tuple(range(n))[::-1],tuple(range((len(Q)-1)*n,len(Q)*n))]; add(m,V,F,smooth=True)
    loft(b,[(-.98,.03,.66,.72),(-.9,.10,.55,.76),(-.65,.16,.42,.78),(-.35,.18,.32,.76),(-.12,.17,.26,.62),(-.05,.14,.24,.5)]); loft(b,[(-.1,.16,.22,.30),(.15,.17,.22,.29),(.34,.16,.24,.34)]); loft(b,[(.32,.19,.28,.66),(.38,.20,.28,.92),(.44,.15,.34,.95),(.48,.06,.45,.9)]); loft(b,[(.42,.06,.42,.50),(.62,.085,.42,.52),(.82,.05,.36,.42)])
    loft(flat('seat','#17140f',.6),[(-.88,.08,.76,.82),(-.75,.13,.75,.86),(-.4,.14,.74,.85),(-.14,.11,.72,.82),(-.06,.05,.70,.76)]); tube(black,[(.40,0,.9),(.34,0,1.06)],.035); loft(b,[(.28,.05,.98,1.10),(.36,.14,.96,1.14),(.46,.09,.98,1.10)]); tube(black,[(.22,.36,1.06),(.32,.18,1.09),(.33,-.18,1.09),(.22,-.36,1.06)],.018); lathe(chrome,[(0,0)],0,0,0,3) if 0 else None
    [tube(steel,[(.34,s*.2,1.1),(.36,s*.3,1.32)],.007) for s in(-1,1)]; [box(black,.36,s*.33,1.30,.02,.14,.09) for s in(-1,1)]; box(glass,.475,0,1.0,.02,.14,.08); box(flat('tl','#7a100c',.2),-.98,0,.62,.03,.14,.06); box(flat('np','#d8d6cc',.5),-1.0,0,.40,.01,.20,.13); tube(steel,[(-.2,-.17,.2),(-.75,-.2,.26),(-.95,-.2,.32)],.045); tube(steel,[(-.15,.1,.2),(-.1,.24,.0)],.012)
    for k,v in ACC.items():
        for i in range(before.get(k,0),len(v[0])): v[0][i]=M@v[0][i]
def street(stage):
    GR[0]='street'
    def grid(m,x0,x1,y0,y1,z,nx,ny,amp,seed=0):
        from mathutils import noise as nz
        V=[Vector((x0+(x1-x0)*i/nx,y0+(y1-y0)*j/ny,z+amp*nz.noise(Vector((i*(x1-x0)/nx*.35+seed,j*(y1-y0)/ny*.35,1))))) for j in range(ny+1) for i in range(nx+1)]; add(m,V,[(j*(nx+1)+i,j*(nx+1)+i+1,(j+1)*(nx+1)+i+1,(j+1)*(nx+1)+i) for j in range(ny) for i in range(nx)],smooth=True)
    grid(road,-60,60,-14,-3.05,0,300,40,.022); grid(path,-60,60,-2.95,-.0,.17,240,8,.014,5); box(path,0,6,-.2,140,12,.34); box(road,0,-20,-.3,140,12.2,.3)
    q=random.Random(4)
    for i in range(110): x=-60+i*1.1; box(kerb if i%7 else slab,x+.5,-3.0+q.uniform(-.015,.015),-.1+q.uniform(-.02,.012),1.07,.17,.29,q.uniform(-.012,.012),0,q.uniform(-.008,.008))
    for x in(-12,-1.5,9.5): 
        box(black,x,-3.32,.0,1.0,.42,.012); [box(iron,x-.45+k*.1,-3.32,.012,.045,.4,.02) for k in range(10)]
    pt=surf('paint','concrete/concrete_floor_worn_001',1.1,'#a9a498',peel=1.1,under='#3d3b39',bev=0)
    for i in range(12): box(pt,-34+i*6,-8.6,.028,2.6,.12,.004)
    # litter, stones, leaves on the ground
    for i in range(260): x,y=q.uniform(-22,24),q.choice((q.uniform(-3.4,-3.1),q.uniform(-2.8,-.3),q.uniform(-9,-3.2))); c=q.choice(['#6b5a35','#8a7a4a','#b8b2a4','#5a4a2f']); s=q.uniform(.02,.07); box(flat('lt'+c,c,.8),x,y,.19 if y>-2.95 else .02,s,s*.7,.004,q.uniform(0,3))
    for x in(-13.2,-1.2+16.6): lamp_post(x,-2.55)
    # overhead cables
    for k in range(9):
        P=[]; 
        for j in range(61): x=-45+j*1.5; u=((x+13.2)%29.8)/29.8; P.append((x,-2.5-.05*k,7.5-k*.12-(1.0+.12*k)*math.sin(u*math.pi)))
        tube(wire,P,.009+.006*(k%3==0),5,0)
    for x,y in((-6.8,-2.6),(16.8,-2.7)): pass
def lamp_post(x,y):
    tube(iron,[(x,y,0),(x,y,8.2)],[.085,.05],10); tube(iron,[(x,y,0),(x,y,1.0)],.12,10); tube(iron,[(x,y,8.0),(x,y-.5,8.45),(x,y-1.6,8.6)],.035,8); box(flat('lh','#4d4b46',.5,bev=.02),x,y-1.9,8.55,.30,.72,.13); box(glow('sod','#ffb45e',420),x,y-1.9,8.535,.2,.5,.012); box(slab,x+.02,y-.12,1.4,.34,.16,.6); [box(iron,x,y,z,.7,.05,.05) for z in(7.6,7.1)]
def tapri(x,y):
    GR[0]='life0'; tin=flat('tin','#4c7a72',.45,.3,bev=.01); box(tin,x,y,.55,1.5,.75,.45); box(steel,x,y,1.0,1.56,.8,.03); [tube(iron,[(x+a*.7,y+b*.34,.1),(x+a*.7,y+b*.34,2.15)],.018) for a in(-1,1) for b in(-1,1)]; box(P_['rust'],x,y-.1,2.15,2.0,1.35,.02,0,.12); [lathe(flat('cw','#1a1a1a',.7),[(0,0)],0,0,0,3) if 0 else tube(flat('rub','#121212',.8),[(x+s*.5+.26*math.cos(a/16*tau),y-.4,.42+.26*math.sin(a/16*tau)) for a in range(17)],.025,6,0) for s in(-1,1)]
    lathe(steel,[(0,0),(.15,0),(.19,.12),(.15,.24),(.05,.28),(0,.28)],x-.35,y,1.1,18); lathe(black,[(0,0),(.16,0),(.16,.07),(0,.07)],x-.35,y,1.03,14); lathe(glow('flame','#3f6cff' if 0 else '#ff8b3a',18),[(0,0),(.07,0),(.0,.05)],x-.35,y,1.09,8)
    for i in range(6): lathe(glass,[(.03,0),(.036,.09)],x+.05+i*.09,y-.22,1.03,10); lathe(flat('chai','#8a5226',.3),[(0,.0),(.03,0),(.034,.065),(0,.065)],x+.05+i*.09,y-.22,1.035,10)
    for i in range(4): lathe(glass,[(0,0),(.09,0),(.09,.22),(.06,.26)],x-.05+i*.21,y+.18,1.03,14); lathe(flat('bis%d'%(i%2),['#b98a4a','#d1b27a'][i%2],.8),[(0,0),(.08,0),(.08,.15),(0,.15)],x-.05+i*.21,y+.18,1.035,12); lathe(flat('lid2','#a02a1c',.4),[(0,0),(.066,0),(.066,.03),(0,.03)],x-.05+i*.21,y+.18,1.29,12)
    lathe(glow('bulb','#ffd9a0',160),[(0,0),(.035,.02),(.04,.05),(.02,.09),(0,.09)],x+.1,y-.2,1.86,12); tube(wire,[(x+.1,y-.2,1.95),(x+.1,y-.1,2.2)],.004); pic('sgc',TX+'chai.png',.15); quad(MM['sgc'],(x-.75,y-.40,.6),(x+.75,y-.40,.6),(x+.75,y-.40,.95),(x-.75,y-.40,.95)); box(flat('stool','#7d2a22',.4),x+1.15,y-.1,.55,.3,.3,.04); [tube(steel,[(x+1.15+a*.12,y-.1+b*.12,.17),(x+1.15+a*.1,y-.1+b*.1,.55)],.01) for a in(-1,1) for b in(-1,1)]
def neighbours():
    global LEAF
    specs=[('nA',surf('pink','concrete/clay_plaster',2.3,'#bf9c8c',age=1,peel=.9,floor=(FH,BASE)),-16.4,4,3.9,5,21,'shut2'),('nB',surf('teal','concrete/clay_plaster',2.5,'#a7b2a4',age=1,peel=.8,floor=(FH,BASE)),-35.5,4,4,4,22,'shut'),('nC',surf('cream','concrete/clay_plaster',2.2,'#cdbf9f',age=1,peel=.7,floor=(FH,BASE)),25.8,4,3.9,6,23,'shut2')]
    for n,m,cx,nb,bay,nf,sd,sk in specs:
        GR[0]=n; facade(m,cx,nb,bay,nf,sd,.6,every=3); q=random.Random(sd); xs=[cx-nb*bay/2+bay*(i+.5) for i in range(nb)]
        for i,x in enumerate(xs): shop(x,bay-.7,['shut','tailor','shut2','kirana'][(i+sd)%4],q); box(m,x-bay/2+.15,.1,0,.34,.4,3.4); box(m,x+bay/2-.15,.1,0,.34,.4,3.4)
        sign('xerox',xs[1],2.8,2.6,.56,-.42,.2)
def far():
    GR[0]='far'; q=random.Random(9)
    box(surf('gnd','concrete/clay_plaster',6,'#6b6052',bev=0),-150,60,-.6,900,900,.25)
    for i in range(120):
        x=(-120+i*5.4 if i<46 else -70-(i-46)*4.6)+q.uniform(-2,2); y=q.uniform(30,120) if i<46 else q.uniform(-6 if i%3 else -40,70); w=q.uniform(8,15); h=q.uniform(14,34) if y<60 else q.uniform(30,95); c=q.choice(['#8d7f6c','#7b736a','#93847a','#a09683','#6f6c68']); m=surf('far'+c,'concrete/clay_plaster',4,c,age=.7,bev=0); box(m,x,y+5,0,w,10,h); [box(slab,x+w/2+.05,y+5,ff*3.1+3,.3,9,.12) for ff in range(int(h/3.1))]; [box(glow('fw1','#ffc98a',5) if q.random()<.25 else flat('fdark','#1d1b1a',.15),x+w/2+.02,y+1.2+kk*2.4,ff*3.1+1,.06,1.2,1.35) for ff in range(int(h/3.1)) for kk in range(4)] if i>=46 else None; nx=int(w/2.3)
        for f in range(int(h/3.1)):
            box(slab,x,y-.15,f*3.1+3,w+.2,.5,.12)
            for k in range(nx):
                X=x-w/2+(k+.5)*w/nx; r=q.random(); mm=glow('fw1','#ffc98a',5) if r<.16 else glow('fw2','#efeedd',4) if r<.24 else glow('fw3','#ff9f5a',3) if r<.3 else flat('fdark','#1d1b1a',.15); box(mm,X,y-.02,f*3.1+1.0,1.2,.06,1.35)
def sky(el=2.0,rot=-128,st=1.15,grey=0):
    w=bpy.data.worlds.new('w'); S.world=w; w.use_nodes=True; t=w.node_tree; b=t.nodes['Background']; k=t.nodes.new('ShaderNodeTexSky'); k.sky_type='MULTIPLE_SCATTERING'; k.sun_disc=True; k.sun_size=math.radians(3.0); k.sun_intensity=.35; k.sun_elevation=math.radians(el); k.sun_rotation=math.radians(rot); k.altitude=10
    for a,v in(('air_density',1.6),('aerosol_density',4.5),('dust_density',4.5),('ozone_density',.6)):
        if hasattr(k,a): setattr(k,a,v)
    # soft broken cloud
    tc=t.nodes.new('ShaderNodeTexCoord'); mp=t.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(1.2,1.2,5); nn=t.nodes.new('ShaderNodeTexNoise'); nn.inputs['Scale'].default_value=1.7; nn.inputs['Detail'].default_value=8; nn.inputs['Roughness'].default_value=.55; mr=t.nodes.new('ShaderNodeMapRange'); mr.inputs['From Min'].default_value=.45; mr.inputs['From Max'].default_value=.72; mx=t.nodes.new('ShaderNodeMix'); mx.data_type='RGBA'; L=t.links.new; L(tc.outputs['Generated'],mp.inputs[0]); L(mp.outputs[0],nn.inputs[0]); L(nn.outputs[0],mr.inputs[0]); m2=t.nodes.new('ShaderNodeMath'); m2.operation='MULTIPLY_ADD'; m2.inputs[1].default_value=.55*(1-grey); m2.inputs[2].default_value=grey*.85; L(mr.outputs[0],m2.inputs[0]); L(m2.outputs[0],mx.inputs[0]); L(k.outputs[0],mx.inputs[6]); hs=t.nodes.new('ShaderNodeHueSaturation'); hs.inputs['Saturation'].default_value=.45-.35*grey; hs.inputs['Value'].default_value=1.25; L(k.outputs[0],hs.inputs['Color']); L(hs.outputs[0],mx.inputs[7]); L(mx.outputs[2],b.inputs[0]); b.inputs[1].default_value=st

def hoarding(g='site'):
    GR[0]=g; q=random.Random(8); t1=surf('tin1','metal/painted_metal_shutter',2.4,'#6f7f63',metal=.2,age=.8,bev=0); t2=surf('tin2','metal/worn_shutter',2.4,'#a08a5c',metal=.2,age=.8,bev=0)
    for i in range(26):
        x=X0-1+i*.86
        if 11<i<16: continue
        box(t1 if (i//4)%2 else t2,x,-.35+q.uniform(-.03,.03),.1,.85,.03,2.5+q.uniform(-.06,.06),q.uniform(-.02,.02),q.uniform(-.03,.03)); 
        if i%3==0: tube(wood,[(x-.4,-.28,.1),(x-.4,-.28,2.9)],.045)
def rubble(n,seed,hgt=1.7):
    q=random.Random(seed); br=surf('brick','concrete/clay_plaster',1.2,'#8d5138',bev=.01); dust=surf('dust','concrete/clay_plaster',1.6,'#92806a',bev=0,bump=1)
    from mathutils import noise as nz
    nx,ny=120,60; f=lambda x,y:hgt*max(0,nz.noise(Vector((x*.16+seed,y*.2,2)))*1.7+.28)*min(1,(y+0)/3)+.12*nz.noise(Vector((x*1.3,y*1.3,5)))+.05
    V=[Vector((X0-1+(BW+2)*i/nx,.2+15*j/ny,0)) for j in range(ny+1) for i in range(nx+1)]
    for v in V: v.z=max(0.02,f(v.x,v.y))
    add(dust,V,[(j*(nx+1)+i,j*(nx+1)+i+1,(j+1)*(nx+1)+i+1,(j+1)*(nx+1)+i) for j in range(ny) for i in range(nx)],smooth=True)
    for i in range(n):
        x,y=q.uniform(X0-.5,X0+BW+.5),q.uniform(.6,13); z=max(0,f(x,y)); big=q.random()<.06; k=conc if q.random()<.45 else br; a,b,c=(q.uniform(.6,1.7),q.uniform(.4,1),q.uniform(.12,.25)) if big else (q.uniform(.1,.32),q.uniform(.08,.2),q.uniform(.06,.14)); box(conc if big else k,x,y,z-.03,a,b,c,q.uniform(0,3),q.uniform(-.6,.6),q.uniform(-.6,.6))
        if big: [tube(P_['rust'],[(x+j*.1,y,z+.1),(x+j*.1+q.uniform(-.2,.2),y-.2,z+q.uniform(.5,1.1)),(x+j*.1+q.uniform(-.4,.4),y-.5,z+q.uniform(.5,1.3))],.008,5,0) for j in range(4)]
def digger(x,y,rz):
    yl=flat('jcb','#c9901c',.4,.1,bev=.02,var=.7); k0={k:len(v[0]) for k,v in ACC.items()}; rb=flat('trk','#1c1a18',.8,var=.5)
    for s in(-1,1):
        tube(rb,[(1.5*math.cos(a/28*tau)*(1 if abs(math.cos(a/28*tau))<.99 else 1),s*1.0,.45+.42*math.sin(a/28*tau)) for a in range(29)],.10,6,0); box(rb,0,s*1.0,.12,2.9,.5,.68); [box(iron,-1.4+i*.2,s*1.0,.80,.10,.56,.05) for i in range(15)]; [box(iron,-1.4+i*.2,s*1.0,.05,.10,.56,.05) for i in range(15)]
    box(rb,0,0,.75,1.2,1.4,.3); box(yl,-.55,0,1.05,2.4,2.2,1.1); box(yl,-1.4,0,1.1,.7,2.3,1.2); box(yl,.55,-.6,1.05,1.3,.95,.6); [box(black,.55+a*.6,-.6+b*.42,1.6,.06,.06,1.25) for a in(-1,1) for b in(-1,1)]; box(yl,.55,-.6,2.85,1.35,.98,.08); quad(glass,(1.17,-1.0,1.65),(1.17,-.2,1.65),(1.17,-.2,2.8),(1.17,-1.0,2.8)); quad(glass,(-.05,-1.08,1.65),(1.15,-1.08,1.65),(1.15,-1.08,2.8),(-.05,-1.08,2.8)); [box(black,-1.76,-.7+i*.2,1.35,.02,.12,.6) for i in range(8)]
    def beam(a,b,h0,h1,w=.32): a,b=Vector(a),Vector(b); d=(b-a).normalized(); u=Vector((-d.z,0,d.x)); V=[p+u*s*h+Vector((0,t*w/2,0)) for p,h in((a,h0),(b,h1)) for s in(-1,1) for t in(-1,1)]; add(yl,V,BF)
    beam((.9,.35,1.4),(3.0,.35,3.9),.26,.34); beam((3.0,.35,3.9),(4.7,.35,3.5),.34,.24); beam((4.5,.35,3.9),(5.6,.35,1.5),.26,.16); tube(steel,[(1.5,.35,1.4),(3.0,.35,3.4)],.06); tube(steel,[(3.2,.35,4.2),(4.4,.35,4.1)],.055); beam((5.6,.35,1.6),(5.3,.35,.5),.3,.42,1.0); beam((5.3,.35,.6),(4.7,.35,.35),.3,.12,1.0); [box(iron,4.65,.35-.4+i*.2,.2,.25,.06,.08) for i in range(5)]
    M=Matrix.Translation((x,y,.35))@Matrix.Rotation(rz,4,'Z')
    for k,v in ACC.items():
        for i in range(k0.get(k,0),len(v[0])): v[0][i]=M@v[0][i]
def frame(nf,net=.6,stalled=False):
    GR[0]='frame'; q=random.Random(6); H=3.1; bamboo=surf('bamboo','wood/dark_wood',.6,'#b3925c',rough=.8,bev=0); gn=N('net'); P=gn.n('TexCoord').outputs['UV']; a=gn.n('BsdfTransparent'); b=gn.n('BsdfDiffuse',i={'Color':lin('#3f6b45' if not stalled else '#5a6b4c')}); nn=gn.noise(gn.n('NewGeometry').outputs['Position'],.8,5); x=gn.n('MixShader',i={0:gn.math('ADD',.42,gn.math('MULTIPLY',nn,.35))}); gn.l(a.outputs[0],x.inputs[1]); gn.l(b.outputs[0],x.inputs[2]); gn.l(x.outputs[0],gn.o.inputs[0])
    brick=surf('blockw','concrete/clay_plaster',1.5,'#a07a63',age=.4,bev=0)
    for f in range(nf+1):
        z=f*H; box(conc,CX,6,z-.18+.2,BW,12,.18); box(conc,CX,.15,z-.45+.2,BW,.3,.3)
        if f==nf: 
            for i in range(NB+1):
                for y in(.2,6,11.8): [tube(P_['rust'],[(X0+BAY*i*.985+.15+a*.12,y+b*.12,z),(X0+BAY*i*.985+.15+a*.14,y+b*.14,z+1.3+q.uniform(-.2,.2))],.013,5) for a in(-1,1) for b in(-1,1)]
            break
        for i in range(NB+1):
            for y in(.2,6,11.8): box(conc,X0+BAY*i*.985+.15,y,z+.02,.38,.38,H-.2)
        for i in range(NB):
            if f<nf-3 and q.random()<.42: box(brick,X0+BAY*(i+.5),3,z+.02,BAY,.12,H-.25)
            if f<nf-4 and q.random()<.3: w_=q.uniform(.4,1)*BAY; box(brick,X0+BAY*i+w_/2+.2,.2,z+.02,w_-.4,.12,q.uniform(.8,2.6))
        if not stalled and f>nf-3:
            for i in range(34): tube(steel if i%3 else P_['rust'],[(X0+q.uniform(.5,BW-.5),q.uniform(.5,10),z+.02)]*1+[(0,0,0)] if 0 else (lambda X,Y:[(X,Y,z+.02),(X,Y,z+H-.2)])(X0+q.uniform(.5,BW-.5),q.uniform(.5,10)),.03,5,0)
    HH=nf*H+(1.5 if not stalled else -2)
    for i in range(18): x_=X0-.6+i*(BW+1.2)/17; tube(bamboo,[(x_+q.uniform(-.06,.06),-.85,0),(x_+q.uniform(-.08,.08),-.85,HH*q.uniform(.86,1.03))],.045,6); tube(bamboo,[(x_,-.35,0),(x_+q.uniform(-.08,.08),-.35,HH*q.uniform(.86,1.0))],.042,6)
    for j in range(int(HH/1.55)): z=1.5+j*1.55; [tube(bamboo,[(X0-1+q.uniform(-.4,.1),y,z+q.uniform(-.08,.08)),(X0+BW+1+q.uniform(-.1,.4),y,z+q.uniform(-.08,.08))],.038,6) for y in(-.88,-.32)]; [tube(bamboo,[(X0-.6+i*(BW+1.2)/17,-1.0,z),(X0-.6+i*(BW+1.2)/17,0,z+.02)],.03,5) for i in range(0,18,2)]
    for i in range(6): x_=X0+i*BW/6; tube(bamboo,[(x_,-.95,1),(x_+BW/6,-.95,HH*.3+i)],.035,6)
    for i in range(5):
        if q.random()<net or i in(1,3):
            z0=q.uniform(3,6) if not stalled else q.uniform(4,12); z1=HH*q.uniform(.7,1.0); n,m=20,26; x0=X0-.5+i*(BW+1)/5; w=(BW+1)/5; V=[];F=[]
            for j in range(m+1):
                for k in range(n+1): u,v=k/n,j/m; tear=(1.6*max(0,math.sin(u*5+i))*(v**6) if stalled else 0); V.append(Vector((x0+u*w,-1.02-.14*math.sin(u*9+v*4+i)*math.sin(v*13+i)-.05*math.sin(v*30),z1-(z1-z0)*v+tear)))
            F=[(j*(n+1)+k,j*(n+1)+k+1,(j+1)*(n+1)+k+1,(j+1)*(n+1)+k) for j in range(m) for k in range(n)]; add(gn.m,V,F,smooth=True)
    if stalled:
        for i in range(260): x_,y=q.uniform(X0-1,X0+BW+1),q.uniform(-.2,3.0); LEAF.append((x_,y,.2,q.uniform(.4,1.3),q.uniform(0,tau),q.uniform(.0,.5),q.randrange(2)))
        for i in range(60): f=q.randrange(1,nf); LEAF.append((q.uniform(X0,X0+BW),.02,f*H+.2,q.uniform(.3,.8),q.uniform(0,tau),q.uniform(.0,.9),1))
def tower(nf,litp):
    GR[0]='tower'; q=random.Random(12); H=3.1; w1=surf('nw1','concrete/beige_wall_001',2.6,'#ddd5c6',k=.5,age=.12,bev=.015); w2=surf('nw2','concrete/beige_wall_001',2.6,'#9c6a50',k=.5,age=.12,bev=.015); al=flat('al','#3a3733',.4,.6); base=4.2
    q2=random.Random(77)
    for f in range(nf):
        z=base+f*H; holes=[]
        for i in range(NB):
            x=X0+BAY*(i+.5); L=q.choice([WARM,TUBE,WARM,DIM]) if q2.random()<litp else None; w=BAY-1.0; holes.append((x,z+.05,w,2.45)); room(x,z,w,2.4,3.2,L,f*50+i)
            for k in range(4): box(al,x-w/2+k*w/3,.12,z+.05,.05,.07,2.42)
            box(al,x,.12,z+2.42,w,.07,.06); quad(glass,(x-w/2,.12,z+.05),(x+w/6,.12,z+.05),(x+w/6,.12,z+2.4),(x-w/2,.12,z+2.4))
            c=CUR[q.randrange(6)]; drape(c,x-w*.36,.42,z+2.4,w*.28,2.3,q.random()*6,12,.05); drape(c,x+w*.36,.42,z+2.4,w*.26,2.3,q.random()*6,10,.05)
            D=1.35; box(w1,x,-D/2,z-.16,BAY-.5,D,.18); quad(glass,(x-BAY/2+.28,-D+.03,z+.08),(x+BAY/2-.28,-D+.03,z+.08),(x+BAY/2-.28,-D+.03,z+1.0),(x-BAY/2+.28,-D+.03,z+1.0)); box(al,x,-D+.03,z+1.0,BAY-.5,.06,.05); [box(al,x+s*(BAY/2-.28),-D+.03,z,.05,.05,1.02) for s in(-1,0,1)]
            for s in(-1,1): quad(glass,(x+s*(BAY/2-.28),-D,z+.08),(x+s*(BAY/2-.28),0,z+.08),(x+s*(BAY/2-.28),0,z+1.0),(x+s*(BAY/2-.28),-D,z+1.0)); box(al,x+s*(BAY/2-.28),-D/2,z+1.0,.05,D,.05)
            if L or q.random()<.4:
                for k in range(q.randrange(2,6)): plant(x+q.uniform(-.4,.4)*w,-D+.25,z+.02,q.uniform(1,1.8),q)
                if q.random()<.35: X=x-w/2+.3; [drape(CLM[q.randrange(10)],X+k*.6,-D+.5,z+2.2,.5,q.uniform(.6,1.1),k,4,.03) for k in range(4)]; tube(wire,[(x-w/2,-D+.5,z+2.2),(x+w/2,-D+.5,z+2.2)],.004)
            if L: box(glow('bl','#ffd19a',40),x,-.4,z+2.72,.14,.14,.03)
        wall_with_holes(w1,X0,X0+BW,z,z+H,holes); [box(w2,X0+BAY*k,-.25,z,.42,.6,H) for k in range(NB+1)]
    for s in(-1,1): box(w1,CX+s*(BW/2+.02),6,0,.25,12,base+nf*H)
    box(w1,CX,6,base+nf*H,BW+.6,12.6,.25); box(w1,CX,-.1,base+nf*H+.25,BW+.5,.15,1.0); box(w1,CX+2,5,base+nf*H,5,5,3.2)
    GR[0]='tower'; st=surf('stone','stone/granite_tile',1.6,'#6f655b',rough=.7,bev=.01); box(st,CX-7,.0,0,6,.5,4.1); box(st,CX+7,.0,0,6,.5,4.1); box(st,CX,.0,3.0,8,.5,1.1); quad(glass,(CX-4,.2,.1),(CX+4,.2,.1),(CX+4,.2,3),(CX-4,.2,3)); [box(al,CX-4+k*1.6,.2,.1,.07,.08,2.95) for k in range(6)]; box(flat('lw','#c8b797',.8),CX,5,0,9,.1,4); box(path,CX,2.5,.05,9,5,.12); [box(glow('lbn','#ffd9a4',60),CX-3+k*2,2.5,3.0,.5,.5,.03) for k in range(4)]; sign('soc',CX,3.12,4.2,.82,-.28,.8,0)
    for k in range(16): plant(CX+(-1 if k%2 else 1)*(4.6+k*.35),-.55,.18,2.6,q)
