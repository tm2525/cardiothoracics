import json,base64,io,sys,numpy as np
from PIL import Image
H='/home/user/cardiothoracics/hilum/data/'
def load(f):
    j=json.load(open(H+f+'.json')); nx,ny,nz=j['n']; per=j['co']*j['ro']; d=np.zeros((nz,ny,nx),np.uint8)
    for s,b in enumerate(j['img']):
        q=np.array(Image.open(io.BytesIO(base64.b64decode(b))).convert('L'))
        for i in range(per):
            k=s*per+i
            if k>=nz: break
            x=i%j['co']*nx;y=i//j['co']*ny; d[k]=q[y:y+ny,x:x+nx]
    return j,d
if __name__=='__main__':
    for f in ['x_rct','x_rcl']:
        j,d=load(f); print(f,{k:(v if len(json.dumps(v))<900 else type(v).__name__+str(len(v))) for k,v in j.items() if k!='img'}); print(d.shape,d.min(),d.max()); 
        print([(a,[[round(t) for t in q] for q in p]) for a,p in j['lab']])
        np.save(f'/home/user/work/{f}.npy',d)
