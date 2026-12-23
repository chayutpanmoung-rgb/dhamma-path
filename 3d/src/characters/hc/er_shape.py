# ช้างเอราวัณ: รูปทรงผิวละเอียด (ลำตัว + หัวต้นแบบ 1 หัว ใช้ 3 ครั้ง) หน้าหัน -Y หน่วยเมตร
import bpy,bmesh,math,sys,numpy as np,os,time
from mathutils import Vector as V,Matrix as M,noise
from mathutils.bvhtree import BVHTree
from PIL import Image
T0=time.time();TAU=math.tau;O='/tmp/hc/out/'
bpy.ops.wm.read_factory_settings(use_empty=True);sc=bpy.context.scene
ss=lambda a,b,x:(lambda t:t*t*(3-2*t))(max(0,min(1,(x-a)/(b-a))))
def obj(n,vs,fs,uvs=None,smooth=True):
    me=bpy.data.meshes.new(n);me.from_pydata([tuple(v) for v in vs],[],fs)
    if uvs:
        l=me.uv_layers.new(name='UVMap')
        for p in me.polygons:
            for li in p.loop_indices: l.data[li].uv=uvs[me.loops[li].vertex_index]
    o=bpy.data.objects.new(n,me);sc.collection.objects.link(o)
    for p in me.polygons: p.use_smooth=smooth
    return o
def spine(P,n):
    P=[np.array(p,float) for p in P];o=[]
    for i in range(n):
        t=i/(n-1)*(len(P)-1);j=min(len(P)-2,int(t));f=t-j;g=lambda q:P[max(0,min(len(P)-1,q))];p0,p1,p2,p3=g(j-1),g(j),g(j+1),g(j+2)
        o.append(.5*((2*p1)+(p2-p0)*f+(2*p0-5*p1+4*p2-p3)*f*f+(3*p1-p0-3*p2+p3)*f**3))
    return o
parts=[]
def ell(c,r,rot=None):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=28,ring_count=16,radius=1);o=bpy.context.object;m=M.Diagonal((*r,1))
    if rot: m=rot.to_4x4()@m
    o.data.transform(M.Translation(V([float(q) for q in c]))@m);parts.append(o)
def limb(P,n=30,k=28,egg=0,ends=1):   # (x,y,z,รัศมีข้าง,รัศมีตั้ง) egg = หลังแคบท้องกว้าง
    S=spine(P,n);vs=[];fs=[]
    for i,p in enumerate(S):
        a,b=S[max(0,i-1)][:3],S[min(n-1,i+1)][:3];t=V(b-a).normalized();sd=V((1,0,0));sd=(sd-t*sd.dot(t)).normalized();up=sd.cross(t).normalized();c=V(p[:3])
        if up.z<0 and egg: up=-up
        for q in range(k):
            an=q/k*TAU;s_=math.sin(an);w=max(.004,p[3])*(1-egg*s_*abs(s_));vs.append(c+sd*(math.cos(an)*w)+up*(s_*max(.004,p[4])))
    for i in range(n-1):
        for q in range(k): fs.append([i*k+q,i*k+(q+1)%k,(i+1)*k+(q+1)%k,(i+1)*k+q])
    fs+=[list(range(k))[::-1],[(n-1)*k+q for q in range(k)]];parts.append(obj('p',vs,fs))
    if ends:
        for p in(S[0],S[-1]): ell(p[:3],(p[3],min(p[3],p[4]),p[4]))
def ap(o):
    d=bpy.context.evaluated_depsgraph_get();n=bpy.data.meshes.new_from_object(o.evaluated_get(d));o.modifiers.clear();o.data=n
    for p in n.polygons: p.use_smooth=True
def fuse(name,vox,it,f=.5):
    bpy.ops.object.select_all(action='DESELECT');[o.select_set(True) for o in parts];bpy.context.view_layer.objects.active=parts[0];bpy.ops.object.join();h=bpy.context.object;h.name=name;parts.clear()
    # normals ออกนอกทุกชิ้น
    bm=bmesh.new();bm.from_mesh(h.data);bmesh.ops.recalc_face_normals(bm,faces=bm.faces);bm.to_mesh(h.data);bm.free()
    m=h.modifiers.new('r','REMESH');m.mode='VOXEL';m.voxel_size=vox;m=h.modifiers.new('s','SMOOTH');m.factor=f;m.iterations=it;ap(h);return h
QK='quick' in sys.argv;VB=.030 if QK else .0150;VH=.016 if QK else .0085
# ---------- หัวต้นแบบ (หัวกลาง) ----------
PIV=V((0,-1.02,2.36))                       # จุดหมุนโคนคอ
NECK=[(0,-.70,2.20,.44,.62),(0,-1.10,2.40,.375,.56),(0,-1.50,2.62,.325,.48),(0,-1.80,2.74,.30,.42)]
TR=[(0,-2.03,2.90,.205,.19),(0,-2.205,2.54,.232,.222),(0,-2.365,2.21,.203,.198),(0,-2.455,1.86,.160,.160),(0,-2.48,1.45,.132,.132),(0,-2.45,1.05,.108,.108),(0,-2.44,.70,.090,.090),(0,-2.52,.44,.076,.074),(0,-2.665,.335,.066,.062),(0,-2.79,.375,.056,.050)]
def head():
    limb(NECK,24,30)
    ell((0,-1.93,2.80),(.345,.375,.43));ell((0,-1.80,2.66),(.335,.34,.42))
    for s in(1,-1):
        ell((s*.150,-1.93,3.055),(.205,.275,.215))                 # กระพองสองข้าง
        ell((s*.095,-2.11,2.84),(.215,.180,.30))                  # หน้าผาก
        limb([(s*.175,-2.17,2.66,.10,.09),(s*.225,-2.07,2.60,.125,.13),(s*.245,-1.93,2.54,.135,.17),(s*.235,-1.78,2.48,.13,.20)],14,20)   # โหนกแก้ม คิ้ว
        ell((s*.205,-1.96,2.38),(.150,.23,.27))                    # แก้ม
        limb([(s*.135,-2.10,2.47,.13,.14),(s*.175,-2.24,2.27,.118,.118),(s*.205,-2.345,2.08,.096,.096),(s*.222,-2.40,1.965,.078,.078)],18,20)   # เบ้างา
        ell((s*.272,-2.135,2.565),(.050,.066,.044))                 # เปลือกตา
    limb(TR,64,28)
    limb([(0,-1.84,2.34,.225,.25),(0,-2.00,2.14,.165,.175),(0,-2.13,1.98,.105,.10),(0,-2.215,1.90,.060,.052),(0,-2.265,1.875,.030,.026)],22,20)   # คางและปากล่าง
    ell((0,-2.815,.415),(.022,.026,.045))                           # จะงอยปลายงวง
    h=fuse('sk',VH,14 if QK else 42,.5);parts.append(h)
    for s in(1,-1): ear(s)
    h=fuse('hhi',VH,3 if QK else 5,.5);return h
# ใบหูช้างเอเชีย: ขอบบนพับ ปลายล่างแหลมมน
EO=[(0,.33),(.10,.44),(.24,.475),(.39,.42),(.50,.28),(.535,.09),(.50,-.12),(.42,-.31),(.32,-.47),(.23,-.545),(.15,-.51),(.09,-.38),(.04,-.22),(0,-.12)]
EA=V((.300,-1.715,2.62))                      # โคนหูด้านซ้ายของช้าง (+x)
EAR_OUT=math.radians(48)                     # มุมกางจากแนวลำตัว
def earpt(s,u,v):                             # u ออกจากโคน 0..0.54, v ตั้ง
    r=min(1,u/.54);a=EAR_OUT+.10*math.sin(v*4+1)-.55*r*r*.5
    # แนวใบ: โคนชิดหัว แล้วกางออก ปลายห่อกลับ
    x=u*math.sin(EAR_OUT)+.055*math.sin(r*math.pi)*1.0;y=u*math.cos(EAR_OUT)-.060*math.sin(r*math.pi)
    wav=.020*r*math.sin(v*13+r*2.2);y+=wav;x+=wav*.4
    top=ss(.27,.47,v)*r;y-=.085*top;z=v-.045*top                          # ขอบบนพับมาข้างหน้า
    y+=.05*ss(-.15,-.5,v);return V((s*(EA.x+x),EA.y+y,EA.z+z))
def ear(s):
    n=54;P=[np.array(p) for p in EO];k=len(P);B=[]
    cl=[P[i] for i in range(k)]
    for i in range(n):
        t=i/n*k;j=int(t);f=t-j;g=lambda q:cl[q%k];p0,p1,p2,p3=g(j-1),g(j),g(j+1),g(j+2);B.append(.5*((2*p1)+(p2-p0)*f+(2*p0-5*p1+4*p2-p3)*f*f+(3*p1-p0-3*p2+p3)*f**3))
    c=np.array((.17,.0));R=12;th=lambda q:.026*(1-q**6)+.013;vs=[];fs=[]
    for side in(1,-1):
        for r in range(R+1):
            q=r/R
            for b in B:
                p=c+(b-c)*q;w=earpt(s,*p);e=.01;nx=(earpt(s,p[0]+e,p[1])-w).cross(earpt(s,p[0],p[1]+e)-w).normalized();u=max(0,p[0]);vs.append(w+nx*side*(th(q)*.5+.030*max(0,1-u/.16)))
    m=(R+1)*n
    for sd in(0,1):
        for r in range(R):
            for i in range(n):
                a,b,c_,d=[sd*m+x for x in(r*n+i,r*n+(i+1)%n,(r+1)*n+(i+1)%n,(r+1)*n+i)];fs.append([a,b,c_,d] if r else [a,c_,d]) if r else fs.append([a,c_,d])
    for i in range(n): a,b=R*n+i,R*n+(i+1)%n;fs.append([a,b,m+b,m+a])
    o=obj('ear',vs,fs);bm=bmesh.new();bm.from_mesh(o.data);bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=.0005);bmesh.ops.recalc_face_normals(bm,faces=bm.faces);bm.to_mesh(o.data);bm.free();parts.append(o)
# ตำแหน่ง 3 หัว: (ชื่อ, โคนคอ, มุมหันขวา/ซ้าย องศา, ขนาด, ก้มเงย)
INST=[('c',V((0,-1.20,2.42)),0,1.0,0),('l',V((.36,-.98,2.30)),50,.90,0),('r',V((-.36,-.98,2.30)),-50,.90,0)]
def TM(i):
    n,p,yw,s,pt=INST[i];return M.Translation(p)@M.Rotation(math.radians(yw),4,'Z')@M.Rotation(math.radians(pt),4,'X')@M.Scale(s,4)@M.Translation(-PIV)
CUTN=V((0,-.97,.20)).normalized();CUTP=V((0,-1.50,2.62))      # ระนาบต่อคอ
# ---------- ลำตัว ----------
def body():
    limb([(0,-1.26,2.10,.34,.50),(0,-.92,2.08,.55,.80),(0,-.40,2.08,.655,.90),(0,.20,2.08,.705,.955),(0,.75,2.08,.675,.89),(0,1.18,2.06,.555,.71),(0,1.46,2.02,.38,.46),(0,1.58,2.00,.22,.26)],60,40,.10)
    for i in range(3):
        m=TM(i);S=[(*(m@V(p[:3])),p[3]*INST[i][3],p[4]*INST[i][3]) for p in NECK]
        # หน้าตัดคอหมุนตามหัว
        n=20;k=30;Q=spine(NECK,n);vs=[];fs=[]
        for a,p in enumerate(Q):
            q0,q1=Q[max(0,a-1)][:3],Q[min(n-1,a+1)][:3];t=V(q1-q0).normalized();sd=V((1,0,0));up=sd.cross(t).normalized()
            for q in range(k): an=q/k*TAU;vs.append(m@(V(p[:3])+sd*math.cos(an)*p[3]+up*math.sin(an)*p[4]))
        for a in range(n-1):
            for q in range(k): fs.append([a*k+q,a*k+(q+1)%k,(a+1)*k+(q+1)%k,(a+1)*k+q])
        fs+=[list(range(k))[::-1],[(n-1)*k+q for q in range(k)]];parts.append(obj('n',vs,fs))
    for s in(1,-1):
        ell((s*.40,-.88,1.95),(.26,.40,.66),M.Rotation(math.radians(-8),3,'X'));ell((s*.36,.98,1.86),(.33,.50,.64),M.Rotation(math.radians(14),3,'X'))
        limb([(s*.415,-.86,1.78,.235,.33),(s*.425,-.90,1.38,.205,.255),(s*.43,-.91,1.05,.175,.200),(s*.43,-.915,.80,.172,.190),(s*.43,-.90,.50,.148,.160),(s*.43,-.905,.27,.168,.180),(s*.43,-.935,.10,.212,.230),(s*.43,-.945,-.02,.222,.240)],40,28)
        limb([(s*.375,1.00,1.78,.285,.43),(s*.395,.92,1.38,.228,.315),(s*.405,.87,1.03,.182,.220),(s*.405,.90,.80,.155,.178),(s*.405,1.00,.52,.132,.152),(s*.405,1.00,.28,.156,.170),(s*.405,.955,.10,.192,.218),(s*.405,.94,-.02,.200,.228)],40,28)
    for s in(1,-1):
        limb([(s*.30,-.42,2.72,.10,.10),(s*.44,-.62,2.40,.13,.16),(s*.50,-.86,2.02,.15,.20),(s*.47,-.98,1.70,.15,.18)],16,18);ell((s*.33,.98,2.42),(.22,.30,.22))
    limb([(0,1.50,2.40,.095,.095),(0,1.635,2.22,.072,.072),(0,1.695,1.90,.052,.052),(0,1.70,1.50,.038,.038),(0,1.69,1.12,.027,.027),(0,1.70,.86,.019,.019)],44,14)
    h=fuse('bhi',VB,6 if QK else 12,.5)
    for v in h.data.vertices: v.co.z=max(0,v.co.z)
    return h
