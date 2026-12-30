# ламінат, ступені, ребриста плитка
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
