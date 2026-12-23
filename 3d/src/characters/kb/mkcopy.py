# สร้างสำเนาของบอส 2 3 4 จากไฟล์ต้นแบบ: python3 mkcopy.py  (แก้ข้อความทีละจุด ถ้าต้นแบบเปลี่ยนจนหาไม่เจอจะหยุด)
import os,sys
A='/home/claude/real/';B=A+'kb/';F={}
for f in('boss.py','boss_parts.py','boss_mat.py','boss_skin.py','boss_pose.py','boss_bake.py','boss_quick.py'): F[f]=open(A+f).read()
def sub(f,a,b,n=1):
    assert a in F[f],(f,'ไม่พบ',a[:80]);F[f]=F[f].replace(a,b) if n<0 else F[f].replace(a,b,n)
p='boss.py'
i=F[p].index('BOSS=dict(');j=F[p].index('KEY=sys.argv[1]');F[p]=F[p][:i]+"exec(open('/home/claude/real/kb/spec.py').read())\n"+F[p][j:]
for q in('parts','quick','skin','bake','mat','pose'): sub(p,"open(RR+'boss_%s.py')"%q,"open(RR+'kb/boss_%s.py')"%q)
sub(p,"s_=sub(s_,\"exec(open('/home/claude/real/fin2.py').read())\"","f_=f_.replace(\"R+'out/'\",\"'/tmp/kb/out/'\").replace(\"R+'out'\",\"'/tmp/kb/out'\");assert \"R+'out\" not in f_\nif __import__('os').environ.get('DRAFT'): f_=f_.replace('S_=1536','S_=640')\ns_=sub(s_,\"exec(open('/home/claude/real/fin2.py').read())\"")
sub('boss_quick.py','/tmp/bt/f/','/tmp/kb/f/',-1)
# ---- หน้า
p='boss_parts.py'
sub(p,"B_=[(s*x,z) for x,z in B_];p_,n_=facepath(B_,80)","B_=[(sE+e*a_,z0+e*b_) for a_,b_ in K['browp']] if K.get('browp') else B_\n    B_=[(s*x,z) for x,z in B_];p_,n_=facepath(B_,80)")
sub(p,"M_=[(s*x,z) for x,z in M_]","M_=K['mustp'](sM,MZ0,MZ1) if K.get('mustp') else M_\n    M_=[(s*x,z) for x,z in M_]")
sub(p,"C_=[(s*x,z) for x,z in C_]","C_=K['beardp'](sM,MZ0,MZ1) if K.get('beardp') else C_\n    C_=[(s*x,z) for x,z in C_]")
sub(p,"q=smoothpath(TP,26)","tx,ty,tz=K.get('tuskv',(1,1,1));TP=TP[:2]+[(b0.x+(q_[0]-b0.x)*tx,y0+(q_[1]-y0)*ty,b0.z+(q_[2]-b0.z)*tz) for q_ in TP[2:]];q=smoothpath(TP,26)")
sub(p,"(x_*1.0,y1+.002,MZ1-.021)],12)","(x_*1.0,y1+.002,MZ1-K.get('fang',(.021,.0036))[0])],12)")
sub(p,"lambda v:.0036*(1-v)**.7+.0002,lambda v:.0036*(1-v)**.7+.0002","lambda v:K.get('fang',(.021,.0036))[1]*(1-v)**.7+.0002,lambda v:K.get('fang',(.021,.0036))[1]*(1-v)**.7+.0002")
# ---- มงกุฎ บ่า ลายผ้า อาวุธ
i=F[p].index("def leaf(");j=F[p].index("nF=CR['flames']");open(B+'_leaf.py','w').write(F[p][i:j]);i=F[p].index("nT=CR['tiers']");j=F[p].index("# กรรเจียกจร");F[p]=F[p][:i]+"exec(open(RR+'kb/crown.py').read())\n"+F[p][j:]
sub(p,"for x,y,z in((0,.0,0),(.016,.010,.030),(.020,.016,.062),(.034,.022,.094),(.060,.026,.128))]","for x,y,z in[(a_*K.get('kan',1),b_*K.get('kan',1),c_*K.get('kan',1)) for a_,b_,c_ in((0,.0,0),(.016,.010,.030),(.020,.016,.062),(.034,.022,.094),(.060,.026,.128))]]")
sub(p,"K.get('karb',(.090,.182))[1],.17,22,4,1,1200)","K.get('karb',(.090,.182))[1],*K.get('karbs',(.17,22,4)),1,1200)")
sub(p,"def rosette(name,c,n,R0,sz,part,gem,up=V((0,0,1)),pet=8,dome=.010,tri=160):","def rosette(name,c,n,R0,sz,part,gem,up=V((0,0,1)),pet=8,dome=.010,tri=160):\n    pet=K.get('pet',pet)")
sub(p,"f=grid(name,f,pet*6" if 0 else "o=grid(name,f,pet*6,14,True,GOA)","o=grid(name,f,max(36,pet*6),14,True,GOA)")
sub(p,"def tongue(name,tc,w0,w1,z1,z0,off,col,edge,tri=420,tip=.28,","def tongue(name,tc,w0,w1,z1,z0,off,col,edge,tri=420,tip=K.get('tip',.28),")
sub(p,"if not K.get('iron'): ring('wr',1.66","if not K.get('shortwr'): ring('wr',1.66")
i=F[p].index("# อินทรธนู: เปลวบนบ่า");j=F[p].index("# ---- เครื่องอกและโซ่");ep=F[p][i:j];F[p]=F[p][:i]+"if K.get('ep','flame')=='flame':\n"+''.join('    '+l+'\n' for l in ep.splitlines())+F[p][j:]
sub(p,"else:\n    for s in(1,-1):\n        P_,N_=spath(","elif ch=='chains':\n    for s in(1,-1):\n        P_,N_=spath(")
sub(p,"if K['left']=='chain':","exec(open(RR+'kb/extra.py').read())\nif K['left']=='chain':")
sub(p,"RH=.0138 if K['weapon']=='sword' else .0155","RH=dict(sword=.0138,axe=.0145,hammer=.0165,lotus=.0125).get(K['weapon'],.0155)")
sub(p,"if K['weapon']=='sword':","if K['weapon'] in('axe','hammer','lotus'): exec(open(RR+'kb/weapon.py').read())\nelif K['weapon']=='sword':")
sub(p,"# ---- กระดูกลม","if K.get('left') in('inkbox','open') or K.get('smoke'): exec(open(RR+'kb/left.py').read())\n# ---- กระดูกลม")
sub(p,"for o in gold:   # เหลี่ยมคม","exec(open(RR+'kb/clean.py').read())\nfor o in gold:   # เหลี่ยมคม")
# ---- ผิว
p='boss_skin.py'
sub(p,"er=np.minimum(np.linalg.norm(PS-np.array(EC),axis=2),np.linalg.norm(PS-np.array(EC)*np.array([-1,1,1]),axis=2));lin_=","exec(open(RR+'kb/skinx.py').read())\ner=np.minimum(np.linalg.norm(PS-np.array(EC),axis=2),np.linalg.norm(PS-np.array(EC)*np.array([-1,1,1]),axis=2));lin_=")
sub(p,"g*np.array([1.,.30,.02])","g*np.array(K.get('eyeg',(1.,.30,.02)))")
p='boss_bake.py'
sub(p,"m=1-S01(.40,.47,d);","d=K['patf'](u,v,fu,fv,d) if K.get('patf') else d;m=1-S01(.40,.47,d);")
sub(p,"m=np.maximum(m,.55*(S01(.60,.64,d)","m=m if not K.get('patf') else 1-S01(.36,.44,d);d=d if not K.get('patf') else 9.;fu,fv=(fu,fv) if not K.get('patf') else (0.,0.);m=np.maximum(m,.55*(S01(.60,.64,d)")
# ---- วัสดุ
p='boss_mat.py'
sub(p,"angle=math.radians(100 if g=='iron' else 48)","angle=math.radians(K.get('ironang',100) if g=='iron' else 48)")
sub(p,"    if wind:\n","    exec(open(RR+'kb/matx.py').read())\n    if wind and K.get('wind'):\n")
# ---- ท่า
p='boss_pose.py'
sub(p,"    if K['weapon']=='sword':\n","    if K['weapon'] in('axe','hammer','lotus'): poseR(t,w)\n    elif K['weapon']=='sword':\n")
sub(p,"    if not w:\n        if K['left']=='hip'","    if K['left'] in('inkbox','open','fist'): poseL(t,w)\n    elif not w:\n        if K['left']=='hip'")
F[p]=F[p].replace("def bosspose(t,w):","exec(open(RR+'kb/posex.py').read())\ndef bosspose(t,w):",1)
for f in F: open(B+f,'w').write(F[f])
print('ok')
