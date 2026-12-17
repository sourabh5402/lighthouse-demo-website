import numpy as np, base64, io, sys
from PIL import Image, ImageFilter
CURVE_X=np.array([0,.08,.25,.5,.75,.9,1.0]);CURVE_Y=np.array([0,.055,.215,.515,.795,.94,1.0])
def look(rgb):
    x=rgb.copy()
    x[...,0]*=1.014; x[...,2]*=0.978                    # warm white balance
    x=np.clip(x,0,1)
    x=np.interp(x,CURVE_X,CURVE_Y)                     # S-curve: deeper blacks, lifted highlights
    lum=(x*[.2126,.7152,.0722]).sum(-1,keepdims=True)
    mx=x.max(-1,keepdims=True);mn=x.min(-1,keepdims=True);sat=(mx-mn)/(mx+1e-6)
    r,g_,b=x[...,0:1],x[...,1:2],x[...,2:3]
    hue=(np.degrees(np.arctan2(np.sqrt(3)*(g_-b),2*r-g_-b))+360)%360
    kraft=np.clip(1-np.abs(hue-30)/22,0,1)               # protect kraft/orange tones
    boost=.22*(1-sat)*np.clip((.85-lum)/.35,0,1)*(1-.85*kraft)   # vibrance, spared on covers and kraft
    x=lum+(x-lum)*(1+boost)
    return np.clip(x,0,1)
src=Image.open('/mnt/user-data/uploads/Pocket_All.png').convert('RGBA')
src=src.crop(src.getchannel('A').point(lambda v:255 if v>8 else 0).getbbox())
src.thumbnail((1100,1100),Image.LANCZOS)
a=np.asarray(src).astype(np.float32)/255;rgb,al=a[...,:3],a[...,3:]
# speck clean-up on bright cover areas: replace small dark spots with local median
img=Image.fromarray((rgb*255).astype(np.uint8));med=np.asarray(img.filter(ImageFilter.MedianFilter(9))).astype(np.float32)/255
dark=((med-rgb).mean(-1)>.07)&(med.mean(-1)>.78)&(al[...,0]>.99)
rgb=np.where(dark[...,None],med,rgb);print('speck px cleaned',int(dark.sum()))
g=look(rgb)
# defringe first: extend opaque colours outward under the transparent edge
def extend(img,rad):
    op=Image.fromarray((np.where(al>.98,img,0)*255).astype(np.uint8));w=Image.fromarray(((al[...,0]>.98)*255).astype(np.uint8))
    num=np.asarray(op.filter(ImageFilter.BoxBlur(rad))).astype(np.float32);den=np.asarray(w.filter(ImageFilter.BoxBlur(rad))).astype(np.float32)[...,None]
    return np.where((al<.98)&(den>4),np.clip(num/np.maximum(den,1),0,1),img)
g=extend(extend(g,3),8)
# gentle texture/clarity
gi=Image.fromarray((g*255+.5).astype(np.uint8)).filter(ImageFilter.UnsharpMask(radius=18,percent=22,threshold=2))
g=np.asarray(gi).astype(np.float32)/255
out=np.concatenate([g,al],-1)
def enc(arr):
    b=io.BytesIO();Image.fromarray((arr*255+.5).astype(np.uint8),'RGBA').save(b,'WEBP',quality=84);return b.getvalue()
open('/home/claude/grade/graded.webp','wb').write(enc(out));open('/home/claude/grade/original.webp','wb').write(enc(a))
# LUT export (colour steps only)
N=33;lines=['TITLE "Lighthouse warm paper"','LUT_3D_SIZE 33','DOMAIN_MIN 0.0 0.0 0.0','DOMAIN_MAX 1.0 1.0 1.0']
grid=np.linspace(0,1,N);B,G,R=np.meshgrid(grid,grid,grid,indexing='ij');cube=np.stack([R,G,B],-1).reshape(-1,3)
res=look(cube.reshape(-1,1,3)).reshape(-1,3)
lines+=[f'{r:.6f} {g_:.6f} {b:.6f}' for r,g_,b in res]
open('/home/claude/grade/Lighthouse warm paper.cube','w').write('\n'.join(lines)+'\n')
# sample colours before/after
for name,(x,y) in {'cover':(800,400),'maroon':(150,560),'green':(330,420),'black':(470,420),'kraft':(565,420)}.items():
    print(name,'#%02X%02X%02X'%tuple((a[y,x,:3]*255).astype(int)),'->','#%02X%02X%02X'%tuple((out[y,x,:3]*255).astype(int)))
