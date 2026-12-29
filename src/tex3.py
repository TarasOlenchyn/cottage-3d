# ламінат, ступені, сланець
import numpy as np,cv2
from PIL import Image
rng=np.random.default_rng(11)
S=np.asarray(Image.open('tex/wall.oak.png').convert('RGB').resize((1536,1536),3)).astype(float)/255;S/=S.mean((0,1))
def grain(L,W):
    x=rng.integers(0,1536-W);y=rng.integers(0,1536);p=np.take(S[:,x:x+W],np.arange(y,y+L)%1536,0)
    return p[::-1] if rng.random()<.5 else p
BASE=np.array([.80,.715,.60])
def plank(L,W):
    b=BASE*(1+rng.normal(0,.03))*(1+np.array([.01,0,-.015])*rng.normal());c=b*(1+(grain(L,W)-1)*.55)
    for e,k in((0,.70),(1,.88)):c[e]*=k;c[-1-e]*=k;c[:,e]*=k;c[:,-1-e]*=k
    return np.clip(c,0,1)
w=190;l=1380;B=np.zeros((2*l,8*w,3))        # 1 px = 1 mm: 1,52 x 2,76 m, волокно вздовж v
for r in range(8):
    o=(r*463+rng.integers(-60,60))%l
    for k in(0,1):B[(np.arange(l)+o+k*l)%(2*l),r*w:(r+1)*w]=plank(l,w)
Image.fromarray((B*255).astype('uint8')).save('tex/lam.png')
Image.fromarray((np.clip(BASE*(1+(S-1)*.55),0,1)*255).astype('uint8')).save('tex/lam_step.png')
Image.fromarray((np.clip(np.array([.79,.725,.63])*(1+(S-1)*.42),0,1)*255).astype('uint8')).save('tex/slat_aspen.png')
# сланець: 4 x 2 листи 610 x 1220, період 2,44 м
N=2440
def fbm(sx,sy,oct,seed,g=.55):
    r=np.random.default_rng(seed);a=np.zeros((N,N),np.float32);k=1
    for i in range(oct):
        n=r.random((max(2,int(sy*2**i)),max(2,int(sx*2**i)))).astype(np.float32);n=np.pad(n,((0,1),(0,1)),'wrap')
        a+=k*cv2.resize(n,(N,N),interpolation=cv2.INTER_CUBIC);k*=g
    return (a-a.min())/(a.max()-a.min())
H=np.zeros((N,N),np.float32);C=np.zeros((N,N,3),np.float32)
for i in range(4):
    for j in range(2):
        s=10*(i*2+j)+3;a=fbm(5,8,7,s);b=fbm(9,16,6,s+1);t=a*9+b*1.2;q=np.floor(t);f=t-q
        ter=(q+np.clip((f-.80)/.20,0,1)**.7)/9   # сколи шарами
        h=.72*ter+.18*b+.10*fbm(140,220,3,s+2)
        v=fbm(4,5,5,s+3);u=fbm(12,20,5,s+4)
        base=np.array([.43,.445,.45])*(1+.05*np.random.default_rng(s).normal());warm=np.array([.46,.43,.39]);cold=np.array([.34,.37,.40])
        m=np.clip((v-.55)*5,0,1)[...,None]*.35;m2=np.clip((.45-u)*5,0,1)[...,None]*.6
        col=base*(1-m)+warm*m;col=col*(1-m2)+cold*m2;col=col*(.55+.75*h[...,None])*(.9+.22*fbm(260,420,2,s+5)[...,None])
        ys=slice(j*1220,(j+1)*1220);xs=slice(i*610,(i+1)*610)
        hh=h[ys,xs].copy();cc=col[ys,xs].copy()
        for e in range(2):cc[e]*=.35;cc[-1-e]*=.35;cc[:,e]*=.35;cc[:,-1-e]*=.35;hh[e]=hh[-1-e]=0;hh[:,e]=0;hh[:,-1-e]=0
        H[ys,xs]=hh;C[ys,xs]=cc
Image.fromarray((np.clip(C,0,1)*255).astype('uint8')).save('tex/slate.png');Image.fromarray((np.clip(H,0,1)*255).astype('uint8')).save('tex/slate_h.png')
