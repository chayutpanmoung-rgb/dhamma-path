# ประกอบ lord_parts.py จากชิ้นย่อย (p_*=ตัดจาก boss_parts, n_*=ของใหม่)
R=lambda f:open('/home/claude/real/ha/'+f+'.txt').read()
def sub(s,a,b,n=1): assert a in s,a[:70];return s.replace(a,b,n)
head=sub(R('p1'),"MT=K['metal'];GOA,GOB=MT['A'],MT['B'];IR=K.get('iron','4b494d');MATG={};wind=[];ember=[]","MT=K['metal'];GOA,GOB=MT['A'],MT['B'];IR='4b494d';MATG={};wind=[];orb=[];PRP=K['prop']")
cap=sub(R('p_cap'),"cg=CR['cap'];cA=GOA if cg=='gold' else IR","cg='gold';cA=GOA")
karb=R('p_karb');karb=sub(karb,"mn=.0042 if 1<j<NV-2 else -.002","mn=KOF+.0042 if 1<j<NV-2 else KOF-.002");karb=sub(karb,"def karb(","KOF=.0145 if jk else 0\ndef karb(")
k2="_nb2=mk('nohead2',PC,[f for f in F if not any(dom[i]=='head' or (dom[i]=='neck_01' and PC[i].z>NK.z+.055) for i in f)]);_nb2.hide_render=True;_nb2.hide_set(True);_bB=bodyB;bodyB=lambda *o:bvh([_nb2]+list(o));karb(K['karb'][0],K['karb'][1],.17,22,5 if YK else 4,1,1300,off=.0045+KOF);bodyB=_bB\n"
belt=sub(R('p_belt'),"o.name[:3] in('pan','sid','fr1','fr2','bk1')","o.name[:3] in('ski','jk','sid','fr1','fr2','bk1','hng')")
i=belt.index("    c=J['calf_'+s];f__=");j=belt.index('\n',i);belt=belt[:i]+"c=J['calf_'+s]".rjust(18)+belt[j:] if 0 else belt
sang=sub(R('p_sang'),"if ch=='sangwan':","if 1:");sang=sub(sang,"GOA,bodyB(),","GOA,_sb,")
grip=sub(R('p_grip'),"RH=.0138 if K['weapon']=='sword' else .0155","RH=dict(club=.0155,vajra=.0135).get(PRP,.0135)")
tong=sub(R('p_tong'),"return add(o,tri,pw)","return add(o,tri,'skirt')")
ep="if K.get('ep'):\n"+''.join('    '+l+'\n' for l in R('p_ep').splitlines())
B=belt
if __name__=='__main__':
    B=sub(B,*[l for l in(("(('ank',AN+.095,AN+.045,.004,3),('cuf',KN-.050,KN-.118,.0115,4))","(('ank',AN+.040,AN+.004,.0035,2),)"),)][0])
    B=sub(B,"ring('ab',.36,.56,.0045,s)","ring('ab',*((.40,.62,.0050) if not jk else ((.36,.62,.0050) if YK else (.50,.66,.0150))),s)")
    B=sub(B,"ring('wr',1.66,1.93,.0035,s,rings=4)","ring('wr',1.42 if YK else 1.68,1.93,.0035,s,rings=6 if YK else 4)")
    B=sub(B,"c0=J['upperarm_'+s].lerp(J['lowerarm_'+s],.46)","c0=J['upperarm_'+s].lerp(J['lowerarm_'+s],.52)")
    open('/home/claude/real/ha/lord_parts.py','w').write("# ชิ้นส่วนของเทพผู้ปกครองชั้น 1-3: เรียกจาก lord.py ต่อท้าย cast.py (บางส่วนมาจาก boss_parts.py)\n"+head+R('n_face')+R('p_hair')+cap+R('n_crown')+R('p_leaf')+R('n_crown2')+R('p_ear')+R('p_hull')+R('n_dress')+karb+k2+R('p_ros')+tong+R('n_panels')+B+ep+R('n_chest')+sang+R('n_tap')+grip+"ZCL=PV+.11\n"+R('n_prop'))
