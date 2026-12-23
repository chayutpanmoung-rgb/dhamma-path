# ชิ้นส่วนยักษ์ลูกน้อง: ยืมฟังก์ชันจาก boss_parts.py เป็นช่วง ๆ แล้วแต่งแบบเรียบ (ผ้าคาดหัว มวยผม สายสะพายหนัง ผ้าเข้ม หอกสั้น)
_B=open(RR+'boss_parts.py').read()
def cut(a,b): i=_B.index(a);return _B[i:_B.index(b,i)]
exec(cut("MT=K['metal']","# ---- ผมท้ายทอยใต้มงกุฎ"))     # ตัวช่วย + คิ้ว หนวด เขี้ยว ฟัน
exec(cut("def leaf(name","nF=CR['flames']"))
exec(cut("def rosette(name","# ---- สนับเพลา"))
# ---- ผมทั้งศีรษะ + มวยผม
az=[0,35,65,95,125,180];zl_=[.056,.052,.040,.028,.004,-.004]
zlow=lambda a:ez+float(np.interp(abs(math.degrees((a+math.pi)%TAU-math.pi)),az,zl_))
def hr_(a,z): p=hray(a,z)[0];return math.hypot(p.x,p.y-cyh)
TOP=V((0,cyh+.012,H));cen_=V((0,cyh,ez+.03))
def dome(u,v):   # u รอบศีรษะ v จากไรผมถึงกระหม่อม
    a=u*TAU;zl=zlow(a)-(.080-.02*abs(math.cos(a)) if math.cos(a)<-.05 else .080*ss(.10,-.05,math.cos(a)))*0;p0=V((math.sin(a)*hr_(a,zl),cyh-math.cos(a)*hr_(a,zl),zl));d0=(p0-cen_);d=d0.lerp(TOP-cen_,v) if v<1 else TOP-cen_;d=d.normalized();h=HBV.ray_cast(cen_+d*.4,-d);p=h[0] if h[0] else cen_+d*.1
    g=.0055+.0016*abs(math.cos(a*17+v*2.5))**.6*(1-v)**.4;return p+d*(g*ss(0,.05,v)-.002*(1-ss(0,.05,v)))
o=grid('hairt',dome,120,34,True,K['hairc']);recalc(o);add(o,560,'head')
def hairf(u,v):  # ท้ายทอย
    a=math.pi+(u-.5)*2*math.radians(70);zt=zlow(a)+.012;zb=ez-.080+.030*abs(u-.5)*2;z=zt+(zb-zt)*v;p,n=hray(a,z);e=min(1,(1-v)/.09,u/.06,(1-u)/.06);return p+n*(-.003+e*(.0085+.0018*abs(math.cos(a*17))**.6))
o=grid('hairb',hairf,100,30,False,K['hairc']);recalc(o);add(o,330,'head')
KT=TOP+V((0,.010,-.006))
def bun(u,v):
    a=u*TAU;f=v*math.pi;r_=.0335*math.sin(f)**.8*(1+.05*math.cos(a*9+v*5));return KT+V((math.sin(a)*r_,-math.cos(a)*r_+.010*v,.004+.056*(1-math.cos(f))/2))
o=grid('bun',bun,60,24,True,K['hairc']);recalc(o);add(o,260,'head')
def bring(u,v): a=u*TAU;b=v*TAU;r_=.0245+.0052*math.cos(b);return KT+V((math.sin(a)*r_,-math.cos(a)*r_,.007+.0065*math.sin(b)))
o=grid('bring',bring,40,13,True,GOB);recalc(o);mat_of(o,'gold',130,'head')
# ---- รัดเกล้าเรียบ: ผ้าคาดหัวแดงหม่น ขอบสำริด กระจังเดียวตรงหน้าผาก
def hb(u,v):
    a=u*TAU;z0=zlow(a)-.002;z=z0+.029*v;d=V((math.sin(a),-math.cos(a),0));rr_=max(hr_(a,z),hr_(a,z0+.008));e=min(1,v/.06,(1-v)/.06);return V((0,cyh,z))+d*(rr_-.003*(1-e)+e*(.0095+.0030*(v<.20 or v>.80)))
o=grid('hband',hb,150,26,True,GOA);m=o.modifiers.new('s','SMOOTH');m.factor=.35;m.iterations=2;bake_mod(o);recalc(o);paint(o,lambda u,v:GOA if v<.20 or v>.80 else (GOB if (u*30)%1<.12 else K['sash']),26);mat_of(o,'gold',700,'head')
zf=zlow(0)+.004;p0=V((0,cyh-hr_(0,zf)-.0105,zf));leaf('fl0',p0,(0,-1,0),(0,.10,1),.050,.0165,'gold',GOB,GOA,110,back=.05,gem=MT['gem'])
for s in(1,-1):
    a=s*.34;zf2=zlow(a)+.006;d=V((math.sin(a),-math.cos(a),0));leaf('fl%d'%s,V((0,cyh,zf2))+d*(hr_(a,zf2)+.0105),d,(-d.x*.1,-d.y*.1,1),.030,.011,'gold',GOB,GOA,60)
    c_=V((s*(EARX-.008),EAR.y-.006,EARZ[0]+.002))   # ห่วงหูเรียบ
    def er_(u,v,c_=c_): a=u*TAU;b=v*TAU;r_=.0105+.0026*math.cos(b);return c_+V((.0026*math.sin(b),math.sin(a)*r_,-.008+math.cos(a)*r_))
    o=grid('er%d'%s,er_,20,8,True,GOA);recalc(o);mat_of(o,'gold',80,'head')
# ---- โจงกระเบนเข้ม ผ้าหน้าผืนเดียว ผ้าคาดเอวผูกปม
_p=cut("pt=pants('pants'","zb_=PV+.105").replace("puff=.040,tri=3000","puff=.030,tri=2300");exec(_p);zb_=PV+.105
P1,P2_,ED=K['panel'],K['panel2'],K['edge']
tongue('bk1',.5,.075,.092,zb_,KN+.10,.010,P1,ED,tri=240,eg=.006)
tongue('fr1',0,.090,.110,zb_,KN+.075,.014,P1,ED,tri=300,eg=.006)
cl0=len(cloth);bl=band('belt',PV+.072,PV+.142,K['sash'],[o for o in cloth if o.name[:3] in('pan','fr1','bk1')],wr=1.1,bodyonly=True,tri=900,thk=.009,knots=.055);K['waistx']=max(v.co.x for v in bl.data.vertices);print('waist',K['waistx'],[o.name for o in cloth[cl0:]])
for o in cloth[cl0:]:   # ชายผ้าคาดเอวขยับตามผ้าหน้า กันผ้าหน้าทะลุ
    if o.name.startswith('beltt'):
        TRI[o.name]=(TRI[o.name][0],TRI['fr1'][1])
        for v in o.data.vertices: v.co.y-=.013*ss(PV+.09,PV-.03,v.co.z)
exec(cut("_bb0=bb;ARMB","for s in 'lr':\n    ring('ab'"))
for s in 'lr':
    for n,a,b,off in(('ab',.40,.50,.0040),('wr',1.80,1.93,.0035)):
        ring(n,a,b,off,s,rings=1,rel=.003,tri=130);o=gold[-1];paint(o,lambda u,v:GOB if .28<v<.72 else GOA,22)
    c=J['calf_'+s];f__=J['foot_'+s];L_=lambda z:c.lerp(f__,(c.z-z)/(c.z-f__.z));ringgrid('ank'+s,L_(AN+.082),L_(AN+.052),.004,GOA,R0=.105,RM=.085,rings=1,rel=.003,tri=300);o=gold.pop();mat_of(o,'gold',120,'@calf_'+s)
    ringgrid('cuf'+s,L_(KN-.060),L_(KN-.108),.0105,K['sash'],R0=.105,RM=.085,rings=2,rel=.0045,tri=300);o=gold.pop();add(o,170,'@calf_'+s)
# ---- สายสะพายหนังเส้นเดียว + หมุดสำริด
xs=AL_.x-.062;pth=[(AL_.x-.075,PV+.098),(-.012,NK.z-.235),(-xs,NK.z-.055)]
ribbon('strap',(pth,pth),.032,K['strap'],bodyB(),th=.006,off=.003,tri=520,nu=20,n=60,edgecol='2a1a11')
h=bodyB().ray_cast(V((-.012,-1,NK.z-.235)),V((0,1,0)));rosette('stud',h[0]+V((0,-.009,0)),(0,-1,.05),.021,1.1,'@spine_03',GOB,pet=6,dome=.008,tri=90)
# ---- หอกสั้น: ปั้นในกรอบมือ
exec(cut("hR=J['hand_r']","if K['weapon']=='sword':"))
y0_,y1_=-1.03,.38;WD='5d4028'
wtube('shaft',[(.0125,y0_)]+[(.0148,y0_+.05+(y1_-y0_-.05)*i/12) for i in range(13)],WD,'wood',300,n=12,colf=lambda u,v:'2a1c12' if .665<v<.78 else ('4a3220' if (v*31+u*2)%1<.25 else None))
wtube('sfoot',[(.0,y0_-.035),(.010,y0_-.028),(.0185,y0_-.004),(.0185,y0_+.03),(.0145,y0_+.036)],GOB,'gold',80,n=14)
wtube('sock',[(.0148,y1_-.045),(.0205,y1_-.038),(.0205,y1_-.026),(.0165,y1_-.016),(.0165,y1_+.018),(.0225,y1_+.026),(.0225,y1_+.036),(.012,y1_+.052)],GOA,'gold',150,n=16)
def sblade(u,v):   # ใบหอกทรงใบข้าว มีสันกลาง
    a=u*TAU;y=y1_+.040+.255*v;w=.0065+.0215*math.sin(min(1,v*1.0)**.62*math.pi)**.9*(1-v*.25) if v<.985 else .0008;x=math.cos(a);z=math.sin(a);return GM(x*w,y,math.copysign(abs(z)**1.3,z)*(.0062*(1-.7*v)+.0004)*(1 if v<.985 else .1))
o=grid('blade',sblade,20,36,True,'b9bec5');recalc(o);paint(o,lambda u,v:'dfe3e6' if abs(math.cos(u*TAU))>.72 else '8d939b',36);mat_of(o,'steel',420,'@hand_r')
def tas(u,v): a=u*TAU;r1=float(np.interp(v,[0,.12,.55,.92,1],[.015,.024,.036,.034,.012]))*(1+.10*math.cos(a*8)*(v>.2));return GM(math.cos(a)*r1,y1_-.034-.088*v,math.sin(a)*r1)
o=grid('tas',tas,40,16,True,K['sash']);recalc(o);add(o,200,'@hand_r')
# ---- แยกหน้าสามเหลี่ยมปาก/ในปากเป็นวัสดุ lip ไม่ให้เกมย้อมสี
def lipsplit(o):
    from PIL import Image as _I
    a=np.maximum(*[np.asarray(_I.open(D+'textures/'+f+'.jpg').convert('L'),np.float32)[::-1]/255 for f in('mpfb_lips','mpfb_inside-mouth')]);n=a.shape[0];m=o.data.materials[0].copy();m.name='lip';m.node_tree.nodes['Principled BSDF'].inputs['Roughness'].default_value=.38;o.data.materials.append(m);ul=o.data.uv_layers.active.data;k=0
    for p in o.data.polygons:
        q=[ul[i].uv for i in p.loop_indices];c=sum((V(t) for t in q),V((0,0)))/len(q);q=[V(t).lerp(c,.12) for t in q]+[c]
        if all(a[min(n-1,int(t.y*n)),min(n-1,int(t.x*n))]>.4 for t in q): p.material_index=1;k+=1
    print('lip',k)
# ---- ท่ายามระวัง: ย่อเข่า หอกตั้งข้างตัว กำปั้นซ้ายยกหน้าเอว
def yakpose(s):
    s=s.replace("REFAX={}\n","REFAX={}\ndef thumbfist():   # หัวแม่มือซ้ายพับทับนิ้วชี้-กลาง\n    bpy.context.view_layer.update();n=PN('l')[0];d=(P['index_02_l'].head-P['index_01_l'].head).normalized();m=lambda a,b,t:P[a].head.lerp(P[b].head,t);A=m('index_02_l','index_03_l',.35)+n*.0;f_=(P['index_02_l'].head-P['pinky_02_l'].head).normalized();o_=((P['index_02_l'].head+P['index_03_l'].head)/2-P['index_01_l'].head);o_=(o_-f_*o_.dot(f_)).normalized()\n    for b_,t_ in(('thumb_01_l',P['index_01_l'].head+n*.030-d*.0+f_*.010),('thumb_02_l',A+n*.020+f_*.004),('thumb_03_l',m('middle_02_l','middle_03_l',.6)+n*.018)):\n        bpy.context.view_layer.update();b=P[b_];c=(b.tail-b.head).normalized();q=(t_-b.head).normalized();x=c.cross(q)\n        if x.length>1e-6: rv(b_,x.normalized(),math.degrees(c.angle(q)))\n",1)
    a="        bpy.context.view_layer.update();mv(J['foot_l'].z-P['foot_l'].head.z)";assert a in s
    s=s.replace(a,"        c_=K['crouch'];[(rv('thigh_'+q,(1,0,0),-c_),rv('calf_'+q,(1,0,0),2*c_),rv('foot_'+q,(1,0,0),-c_)) for q in 'lr'];rv('spine_01',(1,0,0),4);rv('neck_01',(1,0,0),-3)\n"+a)
    b="        else: ik('l',V((AL_.x+.100";assert b in s
    return s.replace(b,"        elif K['left']=='ready': ik('l',V((AL_.x+.030,-.215,PV+.165+.006*s)),(.85,.55,-.25));palm('l',(-.80,.35,-.35),(-.42,-.90,.12));fist('l',(52,64,34));thumbfist()\n"+b)
# จุดภาพที่อบไม่ติด (ดำสนิท) ให้ใช้สีจากจุดใกล้สุด
def fillmiss(c):
    from scipy.ndimage import distance_transform_edt as edt
    ms=c.max(2)<.0015;ix=edt(ms,return_distances=False,return_indices=True);print('miss',round(float(ms.mean()),3));return c[ix[0],ix[1]]
