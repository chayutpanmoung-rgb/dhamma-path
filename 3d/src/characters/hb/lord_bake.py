_bk=open(RR+'boss_bake.py').read();exec(_bk[:_bk.index('def clothpat')])
def motifm(kind,x,y):   # x,y ในช่อง -1..1 คืน (ลายหลัก ลายรอง)
    ax,ay=np.abs(x),np.abs(y);r=np.hypot(x,y);th=np.arctan2(x,y)
    if kind=='lotus':
        lat=1-S01(.030,.060,np.abs(ax+ay-1));pet=0
        for a in(-.95,-.48,0,.48,.95):
            c,s=math.cos(a),math.sin(a);u=x*c-(y+.34)*s;v=x*s+(y+.34)*c;pet=np.maximum(pet,(1-S01(.82,1.0,(u/.115)**2+((v-.33)/.33)**2))*(1-.0*abs(a)))
        return np.maximum(pet,0),np.maximum(lat,1-S01(.05,.08,np.hypot(x,y+.40)))
    if kind=='flower':
        R_=.27+.30*np.abs(np.cos(2.5*th))**.55;f=1-S01(R_-.05,R_,r);c=1-S01(.13,.18,r);d=1-S01(.10,.14,np.hypot(ax-1,ay));st=(1-S01(.02,.05,np.abs(ax+ay-1)))*(S01(.18,.24,np.minimum(np.hypot(ax-1,ay),np.hypot(ax,ay-1))))*.55
        return np.maximum(f*(1-c),st),np.maximum(c,d)
    d=ax**.85+ay**.85;m=np.maximum(S01(.74,.77,d)-S01(.86,.89,d),S01(.42,.45,d)-S01(.55,.58,d));m=np.maximum(m,(1-S01(.10,.13,np.hypot(ax-1,ay)))+(1-S01(.10,.13,np.hypot(ax,ay-1))));fl=(1-S01(.62,.70,r/(.27+.10*np.cos(4*th))));return np.clip(m,0,1),fl*.9
def clothpat(cc):
    x,y,z=PL[...,0],PL[...,1],PL[...,2];kd_=K['motif'];out=cc
    for nm in('pants','tunic'):
        c=np.array(lin(K[nm]));hit=(np.abs(colr-c).max(2)<.012+c.max()*.05)
        an=np.arctan2(x,-(y-CY));sk=nm=='pants';n=26 if sk else 26;ph=.060 if sk else .050
        u=an/TAU*n+.5*0;v=(z-AN)/ph
        if not sk:   # แขนเสื้อ: วัดตามแนวแขน
            for s in 'lr':
                A=np.array(J['upperarm_'+s]);D_=np.array(J['lowerarm_'+s])-A;L_=np.linalg.norm(D_);D_/=L_;q=PL-A;t=q@D_;e=q-t[...,None]*D_;e1=np.cross(D_,[0,1,0]);e1/=np.linalg.norm(e1);e2=np.cross(D_,e1);a2=np.arctan2(e@e1,e@e2);m=(np.abs(x)>AL_.x-.004)&((x>0)==(s=='l'));u=np.where(m,a2/TAU*9,u);v=np.where(m,t/ph+.5,v)
        # ช่องสลับแถวแบบข้าวหลามตัด
        p=np.floor(u+v)+0;q=np.floor(u-v);cx_=(p+q+1)/2;cy_=(p-q)/2;X_=(u-cx_)*2/1;Y_=(v-cy_)*2/1;X_,Y_=np.clip(X_,-1,1),np.clip(Y_,-1,1)
        sc_=1.22 if (kd_=='flower' and not sk) else 1;m1,m2=motifm(kd_,X_*sc_,Y_*sc_)
        lum=np.clip(cc.mean(2,keepdims=True)/max(c.mean(),1e-4),.35,1.08)
        for m,cn in((m1,'pat' if sk else 'tpat'),(m2,'pat2' if sk else 'tpat2')): m=(m*hit)[...,None]*.92;out=out*(1-m)+np.array(lin(K[cn]))*m*lum
        print('pat',nm,round(float(hit.mean()),3))
    return out
