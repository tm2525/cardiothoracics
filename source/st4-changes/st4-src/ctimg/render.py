import numpy as np, json
from PIL import Image, ImageDraw
from scipy.ndimage import map_coordinates
from dec import load
WIN={'med':(-90,330),'ves':(-80,620),'lung':(-1150,150),'bone':(-300,1300),'medn':(-130,200)}
C={}
def vol(f):
    if f not in C:
        j,d=load(f); hu=np.interp(d,j['kv'],j['kh']).astype(np.float32); C[f]=(j,hu)
    return C[f]
def win(a,w):
    lo,hi=WIN[w] if isinstance(w,str) else w
    return (np.clip((a-lo)/(hi-lo),0,1)*255).astype(np.uint8)
def axial(f,k,w,box=None,up=3,avg=0):
    """box in voxels x0,y0,x1,y1"""
    j,h=vol(f); s=h[max(0,k-avg):k+avg+1].mean(0); x0,y0,x1,y1=box or (0,0,s.shape[1],s.shape[0])
    im=Image.fromarray(win(s[y0:y1,x0:x1],w)); return im.resize(((x1-x0)*up,(y1-y0)*up),Image.LANCZOS)
def plane(f,o,u,b,size,w,px=720,thick=0):
    """o centre,u right,b down in mm vox space (x*s0,y*s1,z*s2); size mm"""
    j,h=vol(f); s=np.array(j['s']); o,u,b=map(np.array,(o,u,b)); u=u/np.linalg.norm(u); b=b/np.linalg.norm(b); n=np.cross(u,b)
    t=(np.arange(px)+.5)/px-.5; X,Y=np.meshgrid(t*size,t*size); out=0; off=np.linspace(-thick/2,thick/2,5) if thick else [0]
    for q in off:
        P=o[:,None,None]+u[:,None,None]*X+b[:,None,None]*Y+n[:,None,None]*q; V=P/s[:,None,None]
        out=out+map_coordinates(h,[V[2],V[1],V[0]],order=1,cval=-1024)
    return Image.fromarray(win(out/len(off),w)),(o,u,b,size,px)
def proj(fr,v,f):
    o,u,b,size,px=fr; p=np.array(v)*np.array(vol(f)[0]['s'])-o; n=np.cross(u,b); return (p@u/size+.5)*px,(p@b/size+.5)*px,p@n
