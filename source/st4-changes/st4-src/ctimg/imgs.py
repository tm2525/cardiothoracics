from render import *
import os,sys
PX=600
OUTD='/home/user/work/img'; os.makedirs(OUTD,exist_ok=True)
R='x_rct'; Lg='x_rcl'
jr,_=vol(R); sr=np.array(jr['s']); oo=np.array(jr['o'])
lm={k:np.array([v[0]-oo[0],-(v[2]-oo[2]),v[1]-oo[1]]) for k,v in jr['lm'].items()}
nz=lambda a:np.array(a,float)/np.linalg.norm(a)
P=lambda x,y,z:np.array([x,y,z],float)*sr
Q=lambda x,y,z:np.array([x,y,z],float)*np.array(vol(Lg)[0]['s'])
perp=lambda d,a:nz(d-a*(d@a))
mv,tv,ap,av=lm['mv'],lm['tv'],lm['apex'],lm['av']; ax=nz(ap-mv); ll=np.linalg.norm(ap-mv); mid=mv*.55+ap*.45
def lr(n,want): u=nz(np.cross(n,ax)); return u if u@want>0 else -u
n4=nz(np.cross(mv-ap,tv-ap)); u4=lr(n4,np.array([1,0,0]))
n5=nz(np.cross(av-ap,u4)); b5=nz(av-ap); u5=perp(u4,b5)
n3=nz(np.cross(mv-ap,av-ap)); u3=lr(n3,av-mv)
a=1.32; n2=nz(n4*np.cos(a)+np.cross(ax,n4)*np.sin(a)); u2=nz(np.cross(n2,ax))
us=nz(np.array([1,0,0])-ax*ax[0]); bs=np.cross(ax,us); bs=bs if bs[1]>0 else -bs
avp=P(191,65,78); stj=P(182,66,88); axa=nz(stj-avp); dn=perp(avp-P(189,93,77),axa); rt=np.cross(dn,axa); rt=rt if rt[0]>0 else -rt
svc=P(156,82,92); ivc=P(172,90,32); r=nz(svc-ivc); dbi=perp(P(158,66,64)-P(176,96,76),r)
tvp=P(172,57,54); pv=P(206,51,87); n=nz(np.cross(tvp-avp,pv-avp)); d2=perp(P(196,45,70)-P(185,92,76),n); r2=perp(pv-tvp,d2); r2=nz(r2-n*(r2@n))
asc,arc,des=P(171,68,104),P(191,89,126),P(203,122,100); na=nz(np.cross(asc-arc,des-arc)); dz=perp(np.array([0,0,-1.]),na); ra_=perp(des-asc,dz)
V=(-60,520)
I={}  # name:(vol,o,u,b,size,win,thick,sector)
apt=ap-ax*(-14)
def top(o_probe,b,size): return o_probe+nz(b)*size*.5
I['plax']=(R,top(mv-u3*0-ax*(-18)+u3*88,-u3,160),-ax,-u3,160,V,3,0)
I['psav']=(R,avp+(-0)*dn,rt,-dn,120,V,2,0)
I['psmv']=(R,mv+ax*ll*.1,us,bs,120,V,3,0)
I['pspm']=(R,mv+ax*ll*.45,us,bs,120,V,3,0)
I['psap']=(R,mv+ax*ll*.82,us,bs,120,V,3,0)
I['a4c']=(R,top(ap+ax*12,-ax,150)-u4*16,u4,-ax,150,V,3,0)
I['a5c']=(R,top(ap-b5*12,b5,150)-u5*8,u5,b5,150,V,3,0)
I['a3c']=(R,top(ap+ax*12,-ax,150)+u3*12,u3,-ax,150,V,3,0)
I['a2c']=(R,top(ap+ax*14,-ax,150),u2,-ax,150,V,3,0)
I['ssn']=(R,(asc+des)/2+dz*25,ra_,dz,150,V,3,0)
base=lambda sz,k=34:mv-ax*k+ax*sz*.5
I['me4c']=(R,base(150,48)-u4*16,u4,ax,150,V,3,0)
I['me2c']=(R,base(140,46),u2,ax,140,V,3,0)
I['melax']=(R,base(150,52)+u3*14,u3,ax,150,V,3,0)
I['meav']=(R,avp+dn*6,rt,dn,110,V,2,0)
I['mebi']=(R,(svc+ivc)/2+dbi*10,r,dbi,120,V,3,0)
I['merv']=(R,avp+d2*4,r2,d2,125,V,3,0)
I['measc']=(R,P(178,82,101),[1,0,0],[0,-1,0],110,V,2,0)
I['tgsax']=(R,mv+ax*ll*.45,us,-bs,120,V,3,0)
X=[1,0,0];Y=[0,1,0];Z=[0,0,-1]
for nm,k,cx,cy in [('hc126',126,178,92),('hc115',115,180,92),('hc101',101,184,88),('hc87',87,188,80),('hc72',72,190,80),('hc56',56,200,72),('hc37',37,205,72)]:
    I[nm]=(R,P(cx,cy,k),X,Y,150,V,1.5,0)
I['rcor']=(R,avp,X,Z,120,V,2,0)
I['rsin']=(R,P(189,67,80),rt,dn,75,V,1,0)
M=(-130,200);LW=(-1250,250)
for nm,k in [('cm92',92),('cm82',82),('cm75',75),('cm66',66),('cm60',60),('cm50',50),('cm38',38)]:
    I[nm]=(Lg,Q(232,168,k),X,Y,190,M,3,0)
I['cw_m']=(Lg,Q(224,172,57),X,Y,300,M,2,0);I['cw_l']=(Lg,Q(224,172,57),X,Y,300,LW,0,0);I['cw_b']=(Lg,Q(224,172,57),X,Y,300,(-300,1300),0,0)
for nm,k in [('cl82',82),('cl66',66),('cl50',50),('cl32',32)]: I[nm]=(Lg,Q(224,172,k),X,Y,320,LW,0,0)
I['ccor']=(Lg,Q(224,176,58),X,Z,310,LW,2,0)
I['csr']=(Lg,Q(135,172,58),[0,-1,0],Z,270,LW,0,0);I['csl']=(Lg,Q(330,172,58),[0,-1,0],Z,270,LW,0,0)
I['nod1']=(Lg,Q(112,155,28.5),X,Y,110,LW,0,0);I['nod2']=(Lg,Q(350,185,77.5),X,Y,90,LW,0,0)
I['base']=(Lg,Q(150,225,54),X,Y,130,LW,0,0);I['basem']=(Lg,Q(150,225,50),X,Y,130,M,3,0)
I['calc']=(Lg,Q(235,120,45),X,Y,130,(-130,400),0,0)
I['nodc']=(Lg,Q(112,155,45),X,Z,130,LW,0,0)
F={}
def make(nm):
    f,o,u,b,size,w,th,sec=I[nm]; im,fr=plane(f,np.array(o,float),u,b,size,w,px=PX,thick=th); F[nm]=(f,fr)
    if sec:
        yy,xx=np.mgrid[0:PX,0:PX]; ang=np.degrees(np.arctan2(np.abs(xx-PX/2),yy+4)); m=(ang<sec/2)&(np.hypot(xx-PX/2,yy)<PX*.985); A=np.array(im); A[~m]=0; im=Image.fromarray(A)
    return im
if __name__=='__main__':
    names=sys.argv[1:] or list(I)
    for k in names: make(k).save(f'{OUTD}/{k}.webp',quality=62,method=6)
    for s in range(0,len(names),6):
        S=Image.new('RGB',(1800,1200)); d=ImageDraw.Draw(S)
        for i,nm in enumerate(names[s:s+6]):
            X0,Y0=i%3*600,i//3*600; S.paste(make(nm).convert('RGB'),(X0,Y0))
            for g in range(0,600,100): d.line([(X0+g,Y0),(X0+g,Y0+600)],fill=(0,90,140)); d.line([(X0,Y0+g),(X0+600,Y0+g)],fill=(0,90,140))
            d.text((X0+5,Y0+5),nm,fill=(255,255,0))
            f,fr=F[nm]
            for q,ps in vol(f)[0]['lab']:
                best=min(((abs(proj(fr,p,f)[2]),)+proj(fr,p,f)[:2] for p in ps))
                if best[0]<7 and 0<best[1]<600 and 0<best[2]<600: d.text((X0+best[1],Y0+best[2]),q,fill=(255,60,60)); d.point((X0+best[1],Y0+best[2]))
        S.save(f'ct/{os.environ.get('T','s')}{s//6}.png')
    import glob; print(len(names),sum(os.path.getsize(f'{OUTD}/{k}.webp') for k in names)//1024,'KB')
