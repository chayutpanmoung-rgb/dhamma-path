import * as THREE from "three";
import { mergeGeometries } from "three/examples/jsm/utils/BufferGeometryUtils.js";
const $=id=>document.getElementById(id), TAU=Math.PI*2, clamp=(v,a,b)=>Math.max(a,Math.min(b,v)), lerp=(a,b,t)=>a+(b-a)*t;
let seed=7; const rnd=()=>{ seed=(seed*16807)%2147483647; return seed/2147483647; };
const Q=new URLSearchParams(location.search);

/* ---------- ตัวช่วยปั้นรูปทรง: รวมทุกชิ้นของข้อต่อเดียวกันเป็นก้อนเดียว ---------- */
const col=new THREE.Color();
function paint(g,c){ col.set(c); const n=g.attributes.position.count,a=new Float32Array(n*3); for(let i=0;i<n;i++){a[i*3]=col.r;a[i*3+1]=col.g;a[i*3+2]=col.b;} g.setAttribute("color",new THREE.BufferAttribute(a,3)); return g; }
const M4=new THREE.Matrix4(), QT=new THREE.Quaternion(), EU=new THREE.Euler();
function put(g,c,p,s=[1,1,1],r=[0,0,0]){ M4.compose(new THREE.Vector3(...p),QT.setFromEuler(EU.set(...r)),new THREE.Vector3(...s)); g.applyMatrix4(M4); return paint(g,c); }
const sph=(r,c,p,s,ro,seg)=>put(new THREE.SphereGeometry(r,seg||(r>.2?26:r>.05?16:10),seg?seg/2:(r>.2?18:r>.05?11:7)),c,p,s,ro);
const cyl=(rt,rb,h,c,p,s,ro,v=18)=>put(new THREE.CylinderGeometry(rt,rb,h,v),c,p,s,ro);
const box=(w,h,d,c,p,ro)=>put(new THREE.BoxGeometry(w,h,d),c,p,[1,1,1],ro);
const tor=(R,r,c,p,ro,arc=TAU,s)=>put(new THREE.TorusGeometry(R,r,8,24,arc),c,p,s,ro);
const cone=(r,h,c,p,ro,v=12,s)=>put(new THREE.ConeGeometry(r,h,v),c,p,s,ro);
const CHAR=new THREE.MeshStandardMaterial({vertexColors:true,roughness:.62,metalness:0});
const ROCK=new THREE.MeshStandardMaterial({vertexColors:true,roughness:.95,flatShading:true});
const PROP=new THREE.MeshStandardMaterial({vertexColors:true,roughness:.6,metalness:.15});
const mesh=(list,m,shadow=true)=>{ const o=new THREE.Mesh(mergeGeometries(list),m); o.castShadow=shadow; o.receiveShadow=true; return o; };

/* ---------- ตัวละครจิ๋วหัวโต สัดส่วนเดียวกับต้นแบบเมืองพลเมือง ---------- */
const SKINS=["#f0c9a0","#e0b088","#c99266","#a8754c"];
function chibi(o){
  const root=new THREE.Group(), body=new THREE.Group(), head=new THREE.Group(), hL=new THREE.Group(), hR=new THREE.Group(), sL=new THREE.Group(), sR=new THREE.Group();
  body.position.y=.34; hL.position.set(-.075,.34,0); hR.position.set(.075,.34,0); sL.position.set(-.165,.26,0); sR.position.set(.165,.26,0); head.position.y=.36;
  root.add(body,hL,hR); body.add(sL,sR,head);
  const sk=o.skin, rob=o.robe, K=o.kind, H=.23;
  const leg=[], monk=K==="monk"||K==="nun";
  if(monk){ leg.push(cyl(.05,.045,.2,sk,[0,-.18,0]), sph(.058,sk,[0,-.3,.03],[.85,.55,1.35])); }
  else if(K==="guard"){ leg.push(cyl(.075,.06,.22,sk,[0,-.17,0]), tor(.062,.014,"#e8b84a",[0,-.25,0],[Math.PI/2,0,0]), sph(.075,sk,[0,-.3,.03],[.9,.6,1.35])); }
  else if(K==="sinner"){ leg.push(cyl(.045,.04,.22,sk,[0,-.17,0]), sph(.055,sk,[0,-.3,.03],[.85,.55,1.3])); }
  else { leg.push(cyl(.062,.068,.22,o.pants,[0,-.12,0]), cyl(.06,.058,.08,"#6b4426",[0,-.25,0]), sph(.075,"#5a3820",[0,-.295,.025],[.85,.62,1.35])); }
  hL.add(mesh(leg.map(g=>g.clone()),CHAR)); hR.add(mesh(leg,CHAR));
  const b=[];
  if(monk){ b.push(cyl(.15,.205,.37,rob,[0,-.065,0],[1,1,.95],undefined,26), cyl(.075,.158,.13,rob,[0,.175,0],[1,1,.92],undefined,26));
    for(let i=0;i<4;i++) b.push(tor(.158+i*.011,.007,o.robe2,[0,.08-i*.07,0],[Math.PI/2,.16,0],TAU,[1,.95,1]));
    if(K==="monk") b.push(sph(.075,sk,[-.105,.215,.01],[1,.72,1])); b.push(put(new THREE.TorusGeometry(.17,.028,8,24,Math.PI*1.15),o.robe2,[.01,.12,.015],[.95,1,.9],[.15,.1,-.95])); }
  else if(K==="guard"){ b.push(cyl(.165,.15,.2,sk,[0,.1,0],[1,1,.9],undefined,24), cyl(.08,.165,.1,sk,[0,.24,0],[1,1,.9]), sph(.07,sk,[-.07,.14,.1],[1,.8,.5]), sph(.07,sk,[.07,.14,.1],[1,.8,.5]),
      cyl(.155,.2,.2,"#8e1f1a",[0,-.06,0],[1,1,.95],undefined,24), box(.13,.24,.03,"#c8362a",[0,-.09,.18],[-.12,0,0]), tor(.158,.024,"#e8b84a",[0,.035,0],[Math.PI/2,0,0]), sph(.035,"#f6d774",[0,.035,.165]), tor(.12,.02,"#e8b84a",[0,.23,.02],[Math.PI/2-.3,0,0])); }
  else if(K==="sinner"){ b.push(cyl(.12,.115,.2,sk,[0,.1,0],[1,1,.85],undefined,20), cyl(.06,.12,.09,sk,[0,.235,0],[1,1,.85]), cyl(.12,.17,.17,"#cfc6b4",[0,-.05,0],[1,1,.9],undefined,20)); }
  else { b.push(cyl(.145,.15,.1,o.pants,[0,.02,0]), cyl(.158,.175,.26,o.shirt,[0,.11,0],[1,1,.92],undefined,26), cyl(.07,.158,.1,o.shirt,[0,.285,0],[1,1,.92],undefined,24), cyl(.168,.17,.035,"#6b4426",[0,.06,0],[1,1,.94]), box(.05,.04,.02,"#e8c86a",[0,.06,.16]),
      tor(.085,.034,o.scarf,[0,.315,.005],[Math.PI/2,0,0]), box(.06,.15,.025,o.scarf,[.05,.23,.15],[-.12,0,.12]),
      sph(.13,"#8a5a30",[0,.16,-.17],[1,1.1,.62]), cyl(.05,.05,.24,"#d9c39a",[0,.31,-.18],[1,1,1],[0,0,Math.PI/2]), box(.12,.07,.03,"#6b4426",[0,.12,-.255])); }
  b.push(cyl(.045,.05,.08,sk,[0,.35,0])); body.add(mesh(b,CHAR));
  const arm=(sx)=>{ const a=[], x=sx*.012;
    const cover=monk?(K==="nun"||sx>0):!(K==="guard"||K==="sinner");
    if(cover){ const c=monk?rob:o.shirt; a.push(sph(.064,c,[x,0,0]), cyl(.06,.07,.15,c,[x,-.08,0])); a.push(cyl(.036,.038,.09,sk,[x,-.18,0]), sph(.045,sk,[x,-.24,0],[.9,1.05,.85])); }
    else { const f=K==="guard"?1.25:1; a.push(sph(.056*f,sk,[x,0,0]), cyl(.04*f,.046*f,.2,sk,[x,-.11,0]), sph(.047*f,sk,[x,-.24,0],[.9,1.05,.85])); if(K==="guard") a.push(tor(.055,.014,"#e8b84a",[x,-.05,0],[Math.PI/2,0,0]),tor(.05,.013,"#e8b84a",[x,-.19,0],[Math.PI/2,0,0])); }
    return mesh(a,CHAR); };
  sL.add(arm(-1)); sR.add(arm(1));
  const h=[sph(.25,sk,[0,H,0],[1,.93,.95]), sph(.05,sk,[-.245,H-.02,0],[.5,1,.8]), sph(.05,sk,[.245,H-.02,0],[.5,1,.8])];
  const fz=(dx,dy,out=.004)=>.2375*Math.sqrt(Math.max(0,1-(dx/.25)**2-(dy/.2325)**2))+out, E=H-.02;
  for(const s of [-1,1]){
    h.push(sph(.034,o.eye||"#1a1414",[s*.085,E,fz(.085,-.02,-.006)],[.85,1.25,.45],undefined,14), sph(.011,"#ffffff",[s*.085+.012,E+.018,fz(.09,0,.008)],[1,1,.5]));
    h.push(box(.055,K==="guard"?.02:.012,.012,o.brow||"#2a1d18",[s*.088,E+.068,fz(.088,.05,.002)],[0,0,K==="guard"?s*.42:K==="sinner"?-s*.35:-s*.1]));
    if(K!=="guard") h.push(sph(.03,K==="sinner"?"#b9a79c":"#f0958c",[s*.14,E-.055,fz(.14,-.075,-.004)],[1.2,.7,.3])); }
  if(K==="guard") h.push(tor(.045,.009,"#3a0d0a",[0,E-.085,fz(0,-.1,0)],[0,0,0],Math.PI), cone(.016,.05,"#fff6de",[-.05,E-.07,fz(.05,-.09,.008)]), cone(.016,.05,"#fff6de",[.05,E-.07,fz(.05,-.09,.008)]));
  else if(K==="sinner") h.push(tor(.024,.007,"#6b4a44",[0,E-.1,fz(0,-.11,0)],[0,0,0],Math.PI));
  else h.push(tor(.028,.0065,"#8a3b35",[0,E-.07,fz(0,-.09,0)],[0,0,Math.PI],Math.PI));
  if(o.glasses) for(const s of [-1,1]) h.push(tor(.05,.006,"#30343c",[s*.087,E,fz(.087,-.02,.012)],[0,s*.3,0]));
  const hair=(c,front=true)=>{ const g=new THREE.SphereGeometry(.266,26,14,0,TAU,0,Math.PI*.5); h.push(put(g,c,[0,H+.03,-.012],[1.02,.97,1],[-.36,0,0])); if(front) [[-.14,.125,.062],[-.05,.15,.07],[.05,.15,.07],[.14,.125,.062]].forEach(([x,y,r])=>h.push(sph(r,c,[x,H+y,.15],[1.2,.72,.75]))); for(const s of [-1,1]) h.push(sph(.05,c,[s*.228,H+.05,.015],[.45,1.1,.9])); };
  if(monk){ h.push(sph(.2,"#00000",[0,-9,0])); h.pop(); const g=new THREE.SphereGeometry(.2535,26,12,0,TAU,0,Math.PI*.46); h.push(put(g,o.stubble,[0,H+.012,-.008],[1,.935,.96],[-.32,0,0])); }
  else if(K==="tm"||K==="tf"){ hair("#2a1d18"); if(K==="tf") h.push(sph(.075,"#2a1d18",[0,H+.06,-.28],[1,1,1]), sph(.07,"#2a1d18",[0,H-.09,-.31],[.85,1.7,.8]), tor(.04,.014,o.scarf,[0,H+.03,-.255],[.3,0,0])); }
  else if(K==="sinner") hair("#4a423e",false);
  else if(K==="guard"){ hair("#1d0f0c",false); for(let i=0;i<9;i++){ const a=-1.35+i*.34; h.push(cone(.055,.17,i%2?"#c8362a":"#e2552c",[Math.sin(a)*.24,H+.06+Math.cos(a)*.2,-.07],[-.35,0,-a])); }
    for(const s of [-1,1]) h.push(cone(.038,.16,"#efe0bd",[s*.15,H+.25,.06],[.25,0,-s*.42]));
    h.push(tor(.232,.024,"#e8b84a",[0,H+.105,.004],[Math.PI/2+.12,0,0]), cone(.045,.1,"#f6d774",[0,H+.17,.225],[.1,0,0]), sph(.022,"#d4342a",[0,H+.12,.247])); }
  head.add(mesh(h,CHAR));
  root.userData={body,head,hL,hR,sL,sR,t:rnd()*9}; root.scale.setScalar(o.size||1.35); return root;
}
function gait(c,dt,sp,arms=true){ const u=c.userData; u.t+=dt*(sp>.05?6.2+sp*1.1:1.6); u.w=lerp(u.w||0,sp>.05?Math.min(1,.45+sp*.16):0,1-Math.exp(-dt*12)); const s=Math.sin(u.t), w=u.w;
  u.hL.rotation.x=-s*.72*w; u.hR.rotation.x=s*.72*w; if(arms){ u.sL.rotation.x=s*.62*w; u.sR.rotation.x=-s*.62*w; u.sL.rotation.z=-.12-(1-w)*.03*Math.sin(u.t*.9); u.sR.rotation.z=.12+(1-w)*.03*Math.sin(u.t*.9); }
  u.body.position.y=.34+Math.abs(Math.cos(u.t))*.035*w+(1-w)*Math.sin(u.t)*.006; u.body.rotation.y=s*.09*w; u.body.rotation.x=.07*w; u.head.rotation.y=-s*.05*w; }

/* ---------- เครื่องยนต์ภาพ ---------- */
let LOW=false; try{ LOW=localStorage.getItem("dh3:low")==="1"; }catch(e){} if(Q.has("low")) LOW=true;
const R=new THREE.WebGLRenderer({canvas:$("cv"),antialias:!LOW,powerPreference:"high-performance"});
R.toneMapping=THREE.ACESFilmicToneMapping; R.toneMappingExposure=1.18; R.shadowMap.enabled=!LOW; R.shadowMap.type=THREE.PCFSoftShadowMap;
const S=new THREE.Scene(); S.fog=new THREE.Fog("#5b1a10",15,46); S.background=new THREE.Color("#3a0f0a");
const C=new THREE.PerspectiveCamera(52,1,.1,140);
let PR=1; function fit(){ const w=innerWidth,h=innerHeight; PR=Math.min(LOW?1:1.75,devicePixelRatio||1)*SCALE; R.setPixelRatio(PR); R.setSize(w,h,false); C.aspect=w/h; C.fov=w<h?56:44; C.updateProjectionMatrix(); }
let SCALE=1; addEventListener("resize",fit); fit();
S.add(new THREE.HemisphereLight("#ffd2b4","#7a2a1c",1.5)); const fill=new THREE.DirectionalLight("#fff0e0",1.15); S.add(fill,fill.target);
const key=new THREE.DirectionalLight("#ffd9b0",2.5); key.position.set(-6,13,8); key.castShadow=true; key.shadow.mapSize.set(1024,1024); Object.assign(key.shadow.camera,{left:-11,right:11,top:11,bottom:-11,near:1,far:40}); key.shadow.bias=-.0008; key.shadow.normalBias=.03; S.add(key,key.target);
const rim=new THREE.DirectionalLight("#ff5a22",1.7); rim.position.set(5,4,-10); S.add(rim);

const NOISE=`float h2(vec2 p){return fract(sin(dot(p,vec2(127.1,311.7)))*43758.5453);} float ns(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h2(i),h2(i+vec2(1,0)),f.x),mix(h2(i+vec2(0,1)),h2(i+vec2(1,1)),f.x),f.y);} float fb(vec2 p){float a=.5,s=0.;for(int i=0;i<4;i++){s+=a*ns(p);p=p*2.03+7.1;a*=.5;}return s;}`;
const TIME={value:0}, fogU={fc:{value:new THREE.Color("#5b1a10")}};
const lava=new THREE.ShaderMaterial({uniforms:{t:TIME,...fogU},vertexShader:`varying vec3 w;varying float d;void main(){vec4 p=modelMatrix*vec4(position,1.);w=p.xyz;vec4 v=viewMatrix*p;d=-v.z;gl_Position=projectionMatrix*v;}`,
  fragmentShader:`uniform float t;uniform vec3 fc;varying vec3 w;varying float d;${NOISE}void main(){vec2 p=w.xz*.55;float n=fb(p+vec2(t*.09,t*.03)+fb(p*1.6-t*.06)*1.3);float c=smoothstep(.34,.62,n);vec3 k=mix(vec3(1.,.83,.34),vec3(1.,.3,.04),smoothstep(.18,.42,n));k=mix(k,vec3(.24,.035,.02),c*.92);k*=1.25-.4*c;gl_FragColor=vec4(mix(k,fc,smoothstep(20.,50.,d)*.75),1.);}`});
/* พื้นหินแตกร้าว: วาดเป็นภาพครั้งเดียว */
function groundTex(){ const n=LOW?512:1024, a=document.createElement("canvas"), e=document.createElement("canvas"); a.width=a.height=e.width=e.height=n; const x=a.getContext("2d"), y=e.getContext("2d"); x.fillStyle="#6d3c30"; x.fillRect(0,0,n,n); y.fillStyle="#000"; y.fillRect(0,0,n,n);
  const N=9, P=[]; for(let j=0;j<N;j++) for(let i=0;i<N;i++) P.push([(i+.15+rnd()*.7)/N,(j+.15+rnd()*.7)/N,rnd()]);
  const im=x.getImageData(0,0,n,n), em=y.getImageData(0,0,n,n), D=im.data, G=em.data;
  for(let v=0;v<n;v++) for(let u=0;u<n;u++){ const px=u/n,py=v/n,ci=px*N|0,cj=py*N|0; let d1=9,d2=9,id=0;
    for(let j=-2;j<=2;j++) for(let i=-2;i<=2;i++){ const q=P[((cj+j+N)%N)*N+(ci+i+N)%N]; let dx=Math.abs(q[0]-px),dy=Math.abs(q[1]-py); if(dx>.5)dx=1-dx; if(dy>.5)dy=1-dy; const d=Math.hypot(dx,dy); if(d<d1){d2=d1;d1=d;id=q[2];} else if(d<d2) d2=d; }
    const g=(d2-d1)*N, k=(v*n+u)*4, gr=(Math.random()-.5)*9, edge=clamp(g/.16,0,1), sh=.74+id*.34;
    D[k]=(112*sh+gr)*(.42+.58*edge); D[k+1]=(74*sh+gr)*(.36+.64*edge); D[k+2]=(66*sh+gr)*(.36+.64*edge);
    const hot=clamp(1-g/.085,0,1)*(id>.52?1:.12); G[k]=255*hot; G[k+1]=92*hot*hot; G[k+2]=16*hot*hot; }
  x.putImageData(im,0,0); y.putImageData(em,0,0); return [a,e].map(c=>{ const t=new THREE.CanvasTexture(c); t.wrapS=t.wrapT=THREE.RepeatWrapping; t.repeat.set(3.2,4.6); t.colorSpace=THREE.SRGBColorSpace; t.anisotropy=4; return t; }); }

/* ---------- ฉากขุมที่ 1 สัญชีพนรก ---------- */
const W=8.2, Z0=17, Z1=-16.5, RIV=[{z:6,w:1.35,x:-2.6},{z:-4,w:1.35,x:2.8}], BW=1.25, solids=[], anim=[];
const [gA,gE]=groundTex(); const gMat=new THREE.MeshStandardMaterial({map:gA,emissiveMap:gE,emissive:"#ffffff",emissiveIntensity:.85,roughness:.95});
function slab(z0,z1){ const L=z0-z1, g=new THREE.BoxGeometry(W*2+8,1.2,L,26,1,Math.max(3,L|0)), p=g.attributes.position, u=g.attributes.uv; for(let i=0;i<p.count;i++){ const X=p.getX(i),Z=p.getZ(i)+(z0+z1)/2,top=p.getY(i)>0; if(Math.abs(p.getZ(i))>L/2-.01) p.setZ(i,p.getZ(i)+Math.sin(X*2.1+z0)*.16+Math.sin(X*4.7)*.07); if(top&&Math.abs(X)>W+.6) p.setY(i,.6+(Math.abs(X)-W-.6)*.5); u.setXY(i,(X+13)/26,(Z+22)/44); } g.computeVertexNormals(); const m=new THREE.Mesh(g,gMat); m.position.set(0,-.6,(z0+z1)/2); m.receiveShadow=true; S.add(m); }
slab(Z0+4,RIV[0].z+RIV[0].w); slab(RIV[0].z-RIV[0].w,RIV[1].z+RIV[1].w); slab(RIV[1].z-RIV[1].w,Z1-14);
{ const m=new THREE.Mesh(new THREE.PlaneGeometry(120,120),lava); m.rotation.x=-Math.PI/2; m.position.y=-.42; S.add(m); }
/* สะพานหิน */
RIV.forEach(r=>{ const g=[]; for(let i=0;i<7;i++) g.push(box(BW*2+(i%2?.06:-.06),.2,.52,i%2?"#8d6a58":"#7c5a4b",[(i%3-1)*.03,.02+Math.sin(i/6*Math.PI)*.12,-1.62+i*.54],[Math.cos(i/6*Math.PI)*-.05,(i%3-1)*.02,0]));
  for(const s of [-1,1]) for(const e of [-1,1]) g.push(cyl(.16,.2,.8,"#5c4037",[s*(BW+.12),.35,e*1.75],[1,1,1],[0,0,0],6), sph(.17,"#9a7a66",[s*(BW+.12),.8,e*1.75],[1,.8,1],undefined,8));
  const m=mesh(g,ROCK); m.position.set(r.x,0,r.z); S.add(m); for(const s of [-1,1]) for(const e of [-1,1]) solids.push([r.x+s*(BW+.12),r.z+e*1.75,.22]); });
/* กำแพงหินสองข้าง + เขาไกล */
const rockG=(r,c)=>{ const g=new THREE.IcosahedronGeometry(r,1).toNonIndexed(), p=g.attributes.position; const h={}; for(let i=0;i<p.count;i++){ const k=p.getX(i).toFixed(2)+p.getY(i).toFixed(2)+p.getZ(i).toFixed(2); const f=h[k]||(h[k]=.78+rnd()*.42); p.setXYZ(i,p.getX(i)*f,p.getY(i)*f,p.getZ(i)*f); } return paint(g,c); };
{ const g=[], cs=["#5a2f27","#6a3a2f","#4a2520","#74443a"]; for(let z=Z0+3;z>Z1-4;z-=1.7) for(const s of [-1,1]){ if(RIV.some(r=>Math.abs(r.z-z)<1.9)) continue; const h=1.3+rnd()*2.1, q=rockG(1,cs[rnd()*4|0]); q.scale(1.1+rnd()*.5,h,1.1+rnd()*.4); q.rotateY(rnd()*6); q.translate(s*(W+1.1+rnd()*.7),h*.35,z); g.push(q); if(rnd()<.6){ const t=paint(new THREE.ConeGeometry(.45+rnd()*.35,2.4+rnd()*2.6,5).toNonIndexed(),cs[rnd()*4|0]); t.rotateZ((rnd()-.5)*.3); t.translate(s*(W+2.1+rnd()),1.4,z+rnd()); g.push(t); } }
  S.add(mesh(g,ROCK,false)); }
{ const mt=new THREE.MeshBasicMaterial({color:"#3c120c",fog:false}), m2=new THREE.MeshBasicMaterial({color:"#54190f",fog:false}); [[mt,44,1],[m2,58,1.45]].forEach(([m,d,k])=>{ const sh=new THREE.Shape(); sh.moveTo(-70,-4); for(let x=-70;x<=70;x+=3.5) sh.lineTo(x+rnd()*2,(3+rnd()*7+Math.abs(x)*.05)*k); sh.lineTo(70,-4); const o=new THREE.Mesh(new THREE.ShapeGeometry(sh),m); o.position.set(0,0,-d); S.add(o); }); }
{ const m=new THREE.Mesh(new THREE.SphereGeometry(100,20,14),new THREE.ShaderMaterial({side:THREE.BackSide,depthWrite:false,uniforms:{t:TIME},vertexShader:`varying vec3 p;void main(){p=normalize(position);gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}`,fragmentShader:`uniform float t;varying vec3 p;${NOISE}void main(){float h=p.y;vec3 c=mix(vec3(1.,.36,.1),vec3(.46,.09,.05),smoothstep(-.02,.2,h));c=mix(c,vec3(.11,.025,.035),smoothstep(.16,.62,h));float n=fb(vec2(atan(p.x,-p.z)*3.,h*7.-t*.03)+t*.012);c+=vec3(.42,.11,.03)*smoothstep(.45,.8,n)*(1.-smoothstep(.1,.7,h));gl_FragColor=vec4(c,1.);}`})); m.renderOrder=-1; S.add(m); }
/* ต้นงิ้วหนาม */
function thorn(x,z,h,ro){ const g=[]; g.push(cyl(.1,.22,h,"#40241f",[0,h/2,0],[1,1,1],[0,0,.04],8)); const br=[[.62,.9,.7],[.76,-.8,.6],[.9,.35,.5]]; br.forEach(([k,a,l],i)=>g.push(cyl(.03,.08,l*1.5,"#40241f",[Math.sin(a)*l*.7,h*k+l*.35,(i-1)*.22],[1,1,1],[(i-1)*.3,0,-a],6)));
  for(let i=0;i<26;i++){ const a=i*2.4, y=.3+i/26*(h-.5), r=.2-.1*y/h; g.push(cone(.035,.17,"#c9a98a",[Math.cos(a)*r,y,Math.sin(a)*r],[Math.sin(a)*1.4,0,-Math.cos(a)*1.4],5)); }
  for(let i=0;i<9;i++){ const a=i*2.1; g.push(sph(.075,i%2?"#e2452c":"#f4762f",[Math.cos(a)*(.25+rnd()*.5),h*(.8+rnd()*.32),Math.sin(a)*(.2+rnd()*.35)],[1,.7,1],undefined,7)); }
  const m=mesh(g,PROP); m.position.set(x,0,z); m.rotation.y=ro; S.add(m); solids.push([x,z,.42]); }
thorn(5.6,12.6,3.3,.4); thorn(-6.5,1.4,3.7,2); thorn(-5.9,-9.4,3.4,1.2); thorn(6.7,-10.8,3,3);
/* ก้อนหินกลางทาง */
[[2.6,9.8,.75],[-5.8,10.4,.9],[1.1,1.9,.7],[-2.2,-8.2,.65],[6.6,3.2,.8]].forEach(([x,z,r],i)=>{ const q=rockG(r,["#7b4a3d","#6a3a2f","#80503f"][i%3]); q.translate(0,r*.3,0); const m=mesh([q],ROCK); m.position.set(x,0,z); S.add(m); solids.push([x,z,r*.92]); });
/* ไฟ */
const flameMat=new THREE.ShaderMaterial({transparent:true,depthWrite:false,blending:THREE.AdditiveBlending,uniforms:{t:TIME},vertexShader:`attribute vec3 o;attribute vec3 k;varying vec2 v;varying float s;uniform float t;void main(){v=uv;s=k.z;vec4 c=viewMatrix*modelMatrix*vec4(o,1.);c.xy+=vec2(position.x*k.x,(position.y+.5)*k.y*(.9+.12*sin(t*7.+k.z*9.)));gl_Position=projectionMatrix*c;}`,
  fragmentShader:`uniform float t;varying vec2 v;varying float s;${NOISE}void main(){vec2 p=v;float n=fb(vec2(p.x*3.2+s*7.,p.y*2.6-t*1.75+s*3.));float x=abs(p.x-.5)*2.;float w=(1.-p.y)*.95+.04;float f=1.-smoothstep(w*.35,w,x+(n-.42)*(.35+p.y*1.15));f*=smoothstep(0.,.1,p.y)*(1.-smoothstep(.72,1.,p.y));vec3 c=mix(vec3(1.,.2,.03),vec3(1.,.78,.28),smoothstep(.25,.95,f*(1.18-p.y)));gl_FragColor=vec4(c*f*1.15,f);}`});
const F=[]; const flame=(x,y,z,w,h)=>F.push([x,y,z,w,h,rnd()]);
for(let z=Z0;z>Z1-3;z-=3.1) for(const s of [-1,1]) flame(s*(W+.35+rnd()*.5),0,z+rnd(),1+rnd()*.7,1.7+rnd()*1.5);
RIV.forEach(r=>{ for(let x=-W;x<=W;x+=1.5) if(Math.abs(x-r.x)>BW+.7) flame(x+rnd()*.5,-.4,r.z+(rnd()-.5)*1.1,.7+rnd()*.4,1+rnd()*.8); });
/* กระทะทองแดง */
{ const g=[], x=5,z=-.4; for(let i=0;i<3;i++){ const a=i*TAU/3; g.push(rockG(.36,"#5a352c").translate(Math.cos(a)*.85,.2,Math.sin(a)*.85)); } const w=ROCK; const r=mesh(g,w); r.position.set(x,0,z); S.add(r);
  const pot=mesh([put(new THREE.SphereGeometry(1.15,28,12,0,TAU,Math.PI*.5,Math.PI*.42),"#c26a35",[0,1.42,0],[1,.8,1]), tor(1.15,.085,"#e39a58",[0,1.42,0],[Math.PI/2,0,0]), tor(.16,.04,"#e39a58",[-1.27,1.3,0],[0,Math.PI/2,0]), tor(.16,.04,"#e39a58",[1.27,1.3,0],[0,Math.PI/2,0])],new THREE.MeshStandardMaterial({vertexColors:true,roughness:.35,metalness:.55,side:THREE.DoubleSide,emissive:"#5a1c06",emissiveIntensity:.5}));
  pot.position.set(x,0,z); S.add(pot); const l=new THREE.Mesh(new THREE.CircleGeometry(1.1,28),lava); l.rotation.x=-Math.PI/2; l.position.set(x,1.32,z); S.add(l); for(let i=0;i<4;i++) flame(x+(i-1.5)*.42,.02,z+.2*(i%2),.65,1); solids.push([x,z,1.4]);
  const bub=[]; for(let i=0;i<5;i++){ const b=new THREE.Mesh(new THREE.SphereGeometry(.09,10,8),new THREE.MeshBasicMaterial({color:"#ff8a2a"})); S.add(b); bub.push([b,rnd()*3,(rnd()-.5)*1.3,(rnd()-.5)*1.3]); } anim.push(t=>bub.forEach(([b,o,dx,dz])=>{ const k=(t*.55+o)%1; b.scale.setScalar(Math.sin(k*Math.PI)*1.1); b.position.set(x+dx,1.33+k*.08,z+dz); })); }
/* ประตูขุม */
const GZ=-14.6, gate=new THREE.Group(); gate.position.z=GZ; S.add(gate);
{ const st="#6b4438", s2="#84594a", gd="#e8b84a", g=[]; for(const s of [-1,1]){ g.push(box(1.25,.5,1.35,s2,[s*2.15,.25,0]), box(1,3.5,1.05,st,[s*2.15,2.1,0]), box(1.3,.3,1.35,s2,[s*2.15,3.95,0]), box(1.02,.1,1.07,gd,[s*2.15,.62,0]), box(1.02,.1,1.07,gd,[s*2.15,3.6,0]), box(3.4,2.3,.9,st,[s*4.4,1.1,-.1]), box(3.5,.25,1.1,s2,[s*4.4,2.35,-.1]));
    g.push(cone(.5,.9,s2,[s*2.15,4.5,0],[0,Math.PI/4,0],4), cone(.16,.7,gd,[s*2.15,5.1,0],[0,0,0],8)); for(let i=0;i<4;i++) g.push(cone(.18,.55,gd,[s*(3.1+i*.85),2.7,-.1],[0,0,0],4)); }
  g.push(box(5.9,.6,1.05,st,[0,4.4,0]), box(6.2,.16,1.25,gd,[0,4.75,0])); for(let i=0;i<4;i++){ const w=4.6-i*1.15; g.push(box(w,.36,1-i*.12,i%2?st:s2,[0,5+i*.42,0])); for(const s of [-1,1]) g.push(cone(.13,.6,gd,[s*(w/2+.02),5.25+i*.42,0],[0,0,-s*.5],6)); } g.push(cone(.24,1.35,gd,[0,7.2,0],[0,0,0],10));
  gate.add(mesh(g,PROP)); solids.push([-2.15,GZ,.8],[2.15,GZ,.8]);
  /* หน้ากาฬเหนือประตู */
  const k=[sph(.5,"#8e2f22",[0,4.45,.42],[1.25,.85,.55]), sph(.13,"#ffd36a",[-.23,4.55,.66],[1,1,.6]), sph(.13,"#ffd36a",[.23,4.55,.66],[1,1,.6]), sph(.055,"#2a0d08",[-.23,4.54,.73]), sph(.055,"#2a0d08",[.23,4.54,.73]), sph(.11,"#a53a2a",[0,4.4,.7]), box(.62,.09,.1,"#3a0d08",[0,4.19,.64])]; for(let i=0;i<6;i++) k.push(cone(.05,.14,"#fff1cf",[-.25+i*.1,4.15,.7],[Math.PI,0,0],6)); gate.add(mesh(k,CHAR)); }
const doors=[-1,1].map(s=>{ const p=new THREE.Group(); p.position.set(s*1.65,0,.1); const g=[box(1.62,3.9,.2,"#4d211a",[-s*.82,2.05,0])]; for(let i=0;i<4;i++) g.push(box(1.62,.12,.26,"#b9822f",[-s*.82,.5+i*1.02,0])); for(let i=0;i<4;i++) for(let j=0;j<3;j++) g.push(sph(.065,"#f0c561",[-s*(.32+j*.5),1.01+i*1.02-.02,.12],[1,1,.7],undefined,8)); g.push(tor(.17,.035,"#f0c561",[-s*1.4,1.95,.17],[0,0,0])); p.add(mesh(g,PROP)); gate.add(p); return p; });
/* บันไดสู่ขุมบน โผล่เมื่อผ่าน */
const stairs=new THREE.Group(); stairs.position.set(0,0,GZ-1); S.add(stairs); stairs.visible=false; const steps=[];
{ const m=new THREE.MeshStandardMaterial({color:"#e8b860",emissive:"#d98a2a",emissiveIntensity:.42,roughness:.55}); for(let i=0;i<16;i++){ const b=new THREE.Mesh(new THREE.BoxGeometry(2.7,.24,.78),m); b.position.set(0,.1+i*.34,-i*.72); stairs.add(b); steps.push(b); } }
const glowTex=(()=>{ const c=document.createElement("canvas"); c.width=c.height=128; const x=c.getContext("2d"), g=x.createRadialGradient(64,64,0,64,64,64); g.addColorStop(0,"rgba(255,255,255,1)"); g.addColorStop(.35,"rgba(255,255,255,.35)"); g.addColorStop(1,"rgba(255,255,255,0)"); x.fillStyle=g; x.fillRect(0,0,128,128); return new THREE.CanvasTexture(c); })();
const glow=(c,s,o)=>{ const m=new THREE.Sprite(new THREE.SpriteMaterial({map:glowTex,color:c,transparent:true,opacity:o,blending:THREE.AdditiveBlending,depthWrite:false,fog:false})); m.scale.set(s,s,1); return m; };
const beam=glow("#ffd98a",11,0); beam.position.set(0,3.4,GZ-5); S.add(beam);
/* คบไฟหน้าประตู */
for(const s of [-1,1]){ const m=mesh([cyl(.1,.16,1.5,"#4a2a22",[0,.75,0],[1,1,1],[0,0,0],8), cyl(.34,.18,.3,"#b9822f",[0,1.6,0],[1,1,1],[0,0,0],10)],PROP); m.position.set(s*3.1,0,GZ+2.4); S.add(m); solids.push([s*3.1,GZ+2.4,.4]); flame(s*3.1,1.62,GZ+2.4,.95,1.5); const g=glow("#ff8a3a",4,.42); g.position.set(s*3.1,2.2,GZ+2.4); S.add(g); }
{ const b=new THREE.PlaneGeometry(1,1), g=new THREE.InstancedBufferGeometry(); g.index=b.index; g.setAttribute("position",b.attributes.position); g.setAttribute("uv",b.attributes.uv); const o=new Float32Array(F.length*3),k=new Float32Array(F.length*3); F.forEach((f,i)=>{ o.set([f[0],f[1],f[2]],i*3); k.set([f[3],f[4],f[5]],i*3); }); g.setAttribute("o",new THREE.InstancedBufferAttribute(o,3)); g.setAttribute("k",new THREE.InstancedBufferAttribute(k,3)); g.instanceCount=F.length; const m=new THREE.Mesh(g,flameMat); m.frustumCulled=false; m.renderOrder=3; S.add(m); }
/* ลูกไฟลอย */
{ const n=LOW?70:170, a=new Float32Array(n*3), b=new Float32Array(n); for(let i=0;i<n;i++){ a.set([(rnd()-.5)*22,rnd()*9,Z0-rnd()*38],i*3); b[i]=rnd(); } const g=new THREE.BufferGeometry(); g.setAttribute("position",new THREE.BufferAttribute(a,3)); g.setAttribute("s",new THREE.BufferAttribute(b,1));
  const p=new THREE.Points(g,new THREE.ShaderMaterial({transparent:true,depthWrite:false,blending:THREE.AdditiveBlending,uniforms:{t:TIME,pr:{value:PR}},vertexShader:`attribute float s;uniform float t,pr;varying float a;void main(){vec3 p=position;p.y=mod(p.y+t*(.35+s*.7),9.);p.x+=sin(t*.8+s*30.)*.5;a=(1.-p.y/9.)*(.6+.4*sin(t*5.+s*40.));vec4 v=modelViewMatrix*vec4(p,1.);gl_PointSize=(26.+s*46.)*pr/-v.z;gl_Position=projectionMatrix*v;}`,fragmentShader:`varying float a;void main(){float d=length(gl_PointCoord-.5);gl_FragColor=vec4(vec3(1.,.55,.18)*smoothstep(.5,.05,d)*a,1.);}`})); p.frustumCulled=false; S.add(p); }

/* ---------- ตัวละครในฉาก ---------- */
const LOOK={ m:{kind:"monk",robe:"#e07b1f",robe2:"#b95c12",stubble:"#9b8272"}, f:{kind:"nun",robe:"#e9963a",robe2:"#c0701f",stubble:"#a88e7e"}, tm:{kind:"tm",shirt:"#3f7f9c",pants:"#4c3b57",scarf:"#e8a33a"}, tf:{kind:"tf",shirt:"#b9507a",pants:"#3d4a6b",scarf:"#f0c561"} };
let PG="tm", me; function setMe(g){ PG=g; const old=me; me=chibi({...LOOK[g],skin:SKINS[g==="m"?1:0]}); if(old){ me.position.copy(old.position); me.rotation.copy(old.rotation); S.remove(old); } S.add(me); }
setMe("tm"); me.position.set(0,0,14.5); me.rotation.y=Math.PI;
const guard=chibi({kind:"guard",skin:"#c65a3c",brow:"#1d0f0c",eye:"#2a0f0a",size:2.15}); guard.position.set(0,0,GZ+3.1); S.add(guard); solids.push([0,GZ+3.1,.85]);
{ const sp=mesh([cyl(.022,.022,1.5,"#6b4426",[0,.15,0],[1,1,1],[0,0,0],8), cone(.07,.24,"#e6e9ee",[0,1.02,0],[0,0,0],4), tor(.05,.014,"#e8b84a",[0,.88,0],[Math.PI/2,0,0]), cone(.05,.12,"#d4342a",[0,.82,0],[Math.PI,0,0],8)],PROP); sp.position.set(.4,.02,.13); guard.userData.body.add(sp); guard.userData.sR.rotation.set(-.75,0,.62); guard.userData.sL.rotation.z=-.3; }
const malai=chibi({kind:"monk",skin:"#e6b98f",robe:"#f0a030",robe2:"#c97a18",stubble:"#a78d7c",size:1.45}); malai.position.set(-4.7,.55,10.9); malai.rotation.y=.9; S.add(malai); solids.push([-4.7,10.9,.6]);
{ const h=glow("#ffe0a0",2.3,.34); h.position.set(0,.95,-.12); malai.add(h); const ring=new THREE.Mesh(new THREE.TorusGeometry(.36,.012,8,40),new THREE.MeshBasicMaterial({color:"#ffe6a0"})); ring.position.set(0,.93,-.14); malai.add(ring);
  const lot=[]; for(let j=0;j<2;j++) for(let i=0;i<9;i++){ const a=i/9*TAU+j*.35; lot.push(sph(.13,j?"#ffd0dc":"#f59ab4",[Math.cos(a)*(.24-j*.07),-.1+j*.05,Math.sin(a)*(.24-j*.07)],[.8,.42,1.25],[0,-a+Math.PI/2,0],8)); } malai.add(mesh(lot,CHAR)); }
const sins=[[3.9,8.9],[-5.3,-1.1],[1.9,-1.2],[-4.4,-6.9],[4.6,-8]].map(([x,z],i)=>{ const c=chibi({kind:"sinner",skin:["#a99a8c","#9c8b80","#b3a496"][i%3],brow:"#4a423e",eye:"#3a302c",size:1.18}); c.position.set(x,0,z); S.add(c); return {c,hx:x,hz:z,t:rnd()*9,tx:x,tz:z,st:"walk"}; });
/* เงากลมใต้ตัว ใช้เมื่อปิดเงาจริง */
const blobs=[]; { const m=new THREE.MeshBasicMaterial({map:glowTex,color:"#000",transparent:true,opacity:.6,depthWrite:false}); [[()=>me,1],[()=>guard,1.7],[()=>malai,.9],...sins.map(s=>[()=>s.c,.9])].forEach(([f,s])=>{ const b=new THREE.Mesh(new THREE.PlaneGeometry(s*1.2,s*1.2),m); b.rotation.x=-Math.PI/2; b.position.y=.03; S.add(b); blobs.push([b,f]); }); }
const mark=new THREE.Mesh(new THREE.RingGeometry(.26,.36,28),new THREE.MeshBasicMaterial({color:"#ffe2a0",transparent:true,opacity:0,depthWrite:false})); mark.rotation.x=-Math.PI/2; mark.position.y=.05; S.add(mark);

/* ---------- คุมเกม ---------- */
let mode="title", joy={x:0,y:0}, keys={}, auto=null, yaw=0, pitch=.42, passed=false, open=0, climb=0, near=null, TT=0, shake=0, vel=0, tries=0, dragged=0;
const walkable=(x,z)=>{ if(passed&&Math.abs(x)<1.15&&z<GZ+1.2) return true; if(Math.abs(x)>W-.25||z>Z0-.6||z<GZ+1.05) return false; for(const r of RIV) if(Math.abs(z-r.z)<r.w+.22&&Math.abs(x-r.x)>BW-.18) return false; for(const s of solids) if(Math.hypot(x-s[0],z-s[1])<s[2]+.3) return false; return true; };
const groundY=(x,z)=>{ for(const r of RIV) if(Math.abs(z-r.z)<1.85&&Math.abs(x-r.x)<BW+.1) return .12+Math.cos((z-r.z)/1.85*Math.PI/2)*.12; if(passed&&z<GZ-.7) return clamp((GZ-.7-z)/.72*.34+.2,0,6); return 0; };
function move(dx,dz){ const p=me.position; if(walkable(p.x+dx,p.z+dz)){ p.x+=dx; p.z+=dz; return true; } if(walkable(p.x+dx,p.z)){ p.x+=dx; return true; } if(walkable(p.x,p.z+dz)){ p.z+=dz; return true; } const l=Math.hypot(dx,dz)||1, nx=-dz/l*.75, nz=dx/l*.75; for(const s of [1,-1]) if(walkable(p.x+nx*s*l+dx*.2,p.z+nz*s*l+dz*.2)){ p.x+=nx*s*l+dx*.2; p.z+=nz*s*l+dz*.2; return true; } return false; }
/* หาทางเดินเองเมื่อแตะพื้น: ผ่านสะพานตามลำดับ */
function route(tx,tz){ const z=me.position.z, w=[], dir=tz<z?-1:1; (dir<0?RIV:[...RIV].reverse()).forEach(r=>{ if((z-r.z)*(tz-r.z)<0) w.push([r.x,r.z-dir*2.1],[r.x,r.z+dir*2.1]); }); w.push([tx,tz]); return w; }
const say=(who,html,btn,cb)=>{ mode="talk"; stopMove(); $("dlgN").textContent=who; $("dlgT").innerHTML=html; $("dlgB").textContent=btn; $("dlg").classList.add("on"); $("dlgB").onclick=()=>{ $("dlg").classList.remove("on"); mode="play"; cb&&cb(); }; };
function stopMove(){ joy={x:0,y:0}; auto=null; keys={}; $("knob").style.transform=""; }
const toast=t=>{ const e=$("toast"); e.textContent=t; e.classList.add("on"); clearTimeout(toast.t); toast.t=setTimeout(()=>e.classList.remove("on"),2600); };
const QS=["ชมพูทวีปสมัยพุทธกาลแบ่งเป็น 2 ส่วน ได้แก่อะไร แต่ละส่วนมีลักษณะต่างกันอย่างไร และบ้านเกิดของเจ้าชายสิทธัตถะอยู่ในแคว้นใด"]; let tmr=0, left=300;
function ask(){ mode="ask"; stopMove(); $("qT").textContent=QS[0]; $("ans").value=""; $("err").textContent=""; $("send").disabled=false; $("send").textContent="ส่งคำตอบ"; $("sheet").classList.add("on"); left=300; clearInterval(tmr); const tick=()=>{ $("time").textContent=`${left/60|0}:${String(left%60).padStart(2,"0")}`; $("bar").style.width=left/3+"%"; if(left--<=0){ clearInterval(tmr); closeAsk(); toast("หมดเวลา กลับไปคุยใหม่ได้"); } }; tick(); tmr=setInterval(tick,1000); }
function closeAsk(){ clearInterval(tmr); $("sheet").classList.remove("on"); $("ans").blur(); mode="play"; }
["paste","drop"].forEach(e=>$("ans").addEventListener(e,ev=>{ ev.preventDefault(); $("err").textContent="ต้องพิมพ์เอง วางข้อความไม่ได้"; }));
$("later").onclick=closeAsk;
$("send").onclick=()=>{ const a=$("ans").value.trim(); if(a.replace(/\s+/g,"").length<20){ $("err").textContent="เขียนอธิบายเป็นประโยค อย่างน้อย 20 ตัวอักษร"; return; } $("send").disabled=true; $("send").textContent="กำลังตรวจ…"; setTimeout(()=>{ closeAsk(); const ok=/มัชฌิม|ปัจจันต|สักกะ/.test(a); ok?win():lose(); },900); };
function lose(){ tries++; shake=1; say("นายนิรยบาล","ยังไม่ผ่าน! ลองนึกถึงคำว่า <b>มัชฌิมชนบท</b> แล้วกลับมาตอบข้าใหม่","ขอคิดก่อน"); }
function win(){ say("นายนิรยบาล","<b>ผ่าน!</b> ปัญญาของเจ้าเปิดประตูขุมนี้แล้ว จงไต่บันไดขึ้นไปเถิด","ไปต่อ",()=>{ passed=true; stairs.visible=true; shake=.7; solids.splice(solids.findIndex(s=>s[0]===0&&s[1]===GZ+3.1),1); guard.userData.to=2.2; toast("ประตูเปิดแล้ว เดินขึ้นบันไดได้เลย"); $("goal").innerHTML="เดินผ่านประตู แล้วขึ้นบันได"; }); }
const MSAY=["ทุกข์นี้เกิดจากความประมาท ทางพ้นทุกข์คือปัญญา ข้ามสะพานหินไปหานายนิรยบาลที่ประตูเถิด","อย่าท้อ ตอบด้วยปัญญาของตนเอง บันไดอยู่ข้างหน้าแล้ว","ขุมนี้ชื่อ สัญชีพ แปลว่า คืนชีพ ผู้ใช้กรรมล้มลงแล้วก็ฟื้นขึ้นมารับผลกรรมอีก"]; let mi=0;
function act(){ if(mode!=="play"||!near) return; if(near==="guard"){ passed?say("นายนิรยบาล","เจ้าผ่านแล้ว ขึ้นบันไดไปเถิด","ครับ/ค่ะ"):say("นายนิรยบาลผู้เฝ้าขุม 1","หยุดก่อน! ใครจะผ่านประตูนี้ ต้องตอบคำถามข้าให้ได้ใจความ","รับคำถาม",ask); } else say("พระมาลัย",MSAY[mi++%3],"สาธุ"); }
$("act").onclick=act;
$("start").onclick=()=>{ $("title").classList.add("off"); $("hud").classList.add("on"); mode="play"; if(!Q.has("bot")) setTimeout(()=>say("พระมาลัย",MSAY[0],"สาธุ"),700); };
document.querySelectorAll("#pick button").forEach(b=>b.onclick=()=>{ document.querySelectorAll("#pick button").forEach(x=>x.classList.toggle("on",x===b)); setMe(b.dataset.g); });
const lowB=()=>$("low").textContent=LOW?"ภาพ: เบา":"ภาพ: สวย"; lowB(); $("low").onclick=()=>{ try{ localStorage.setItem("dh3:low",LOW?"0":"1"); }catch(e){} location.reload(); };
$("again").onclick=()=>location.reload();
/* จอยสติ๊ก */
{ const j=$("joy"); let id=null,cx,cy; const mv=e=>{ let x=e.clientX-cx,y=e.clientY-cy; const l=Math.hypot(x,y),m=44; if(l>m){x*=m/l;y*=m/l;} $("knob").style.transform=`translate(${x}px,${y}px)`; const k=Math.max(0,(Math.min(l,m)/m-.12)/.88); joy=l?{x:x/Math.max(1,Math.hypot(x,y))*k,y:y/Math.max(1,Math.hypot(x,y))*k}:{x:0,y:0}; auto=null; };
  j.addEventListener("pointerdown",e=>{ if(mode!=="play") return; id=e.pointerId; j.setPointerCapture(id); const r=j.getBoundingClientRect(); cx=r.left+r.width/2; cy=r.top+r.height/2; mv(e); }); j.addEventListener("pointermove",e=>{ if(e.pointerId===id&&mode==="play") mv(e); }); const up=e=>{ if(e.pointerId===id){ id=null; joy={x:0,y:0}; $("knob").style.transform=""; } }; j.addEventListener("pointerup",up); j.addEventListener("pointercancel",up); }
/* แตะพื้นเพื่อเดิน / ลากเพื่อหมุนกล้อง */
{ const ray=new THREE.Raycaster(), pl=new THREE.Plane(new THREE.Vector3(0,1,0),0), v=new THREE.Vector3(); let id=null,x0,y0,xl,yl,mvd=0; const c=$("cv");
  c.addEventListener("pointerdown",e=>{ if(mode!=="play"||id!==null) return; id=e.pointerId; x0=xl=e.clientX; y0=yl=e.clientY; mvd=0; });
  c.addEventListener("pointermove",e=>{ if(e.pointerId!==id) return; mvd=Math.max(mvd,Math.hypot(e.clientX-x0,e.clientY-y0)); if(mvd>10){ yaw-=(e.clientX-xl)*.007; pitch=clamp(pitch+(e.clientY-yl)*.004,.2,.85); dragged=1.6; } xl=e.clientX; yl=e.clientY; });
  const up=e=>{ if(e.pointerId!==id) return; id=null; if(mvd>10||mode!=="play"||e.type==="pointercancel") return; ray.setFromCamera({x:e.clientX/innerWidth*2-1,y:1-e.clientY/innerHeight*2},C); if(ray.ray.intersectPlane(pl,v)){ const tz=clamp(v.z,passed?GZ-9:GZ+1.3,Z0-1), tx=clamp(v.x,-W+.4,W-.4); if(Math.hypot(tx-me.position.x,tz-me.position.z)<26){ auto=route(tx,tz); mark.position.set(tx,.06,tz); mark.material.opacity=.9; } } }; c.addEventListener("pointerup",up); c.addEventListener("pointercancel",up); }
addEventListener("keydown",e=>{ if(mode==="ask") return; keys[e.key.toLowerCase()]=1; if((e.key===" "||e.key==="Enter")&&mode==="play"&&near){ e.preventDefault(); act(); } }); addEventListener("keyup",e=>{ delete keys[e.key.toLowerCase()]; }); addEventListener("blur",()=>{ keys={}; });

/* ---------- ลูปหลัก ---------- */
const turn=(o,a,k)=>{ let d=(a-o.rotation.y+Math.PI)%TAU; if(d<0) d+=TAU; o.rotation.y+=(d-Math.PI)*k; }; const cp=new THREE.Vector3(), ct=new THREE.Vector3(), tp=new THREE.Vector3(), tt=new THREE.Vector3(); let snap=true;
function step(dt){ TT+=dt; TIME.value=TT; const p=me.position; let mx=0,mz=0;
  if(mode==="play"){ let jx=joy.x+(keys.d||keys.arrowright?1:0)-(keys.a||keys.arrowleft?1:0), jy=joy.y+(keys.s||keys.arrowdown?1:0)-(keys.w||keys.arrowup?1:0); const l=Math.hypot(jx,jy); if(l>1){jx/=l;jy/=l;}
    if(l>.02){ auto=null; mx=jx*Math.cos(yaw)+jy*Math.sin(yaw); mz=-jx*Math.sin(yaw)+jy*Math.cos(yaw); if(dragged<=0) yaw-=jx*(jy<.35?.95:.2)*dt; }
    else if(auto&&auto.length){ const [ax,az]=auto[0], d=Math.hypot(ax-p.x,az-p.z); if(d<.28) auto.shift(); else { mx=(ax-p.x)/d; mz=(az-p.z)/d; if(dragged<=0){ let dy=(Math.atan2(-mx,-mz)-yaw+Math.PI)%TAU; if(dy<0) dy+=TAU; dy-=Math.PI; if(Math.abs(dy)<2.2) yaw+=dy*dt*.7; } } } }
  dragged-=dt; const want=Math.hypot(mx,mz)*4.1; vel=lerp(vel,want,1-Math.exp(-dt*(want?10:16)));
  if(want>.05){ turn(me,Math.atan2(mx,mz),1-Math.exp(-dt*13)); if(!move(mx/Math.hypot(mx,mz)*vel*dt,mz/Math.hypot(mx,mz)*vel*dt)&&auto){ auto.st=(auto.st||0)+dt; if(auto.st>.6) auto=null; } }
  gait(me,dt,want>.05?vel:0); p.y=lerp(p.y,groundY(p.x,p.z),1-Math.exp(-dt*14));
  mark.material.opacity=Math.max(0,mark.material.opacity-dt*(auto?.25:2)); mark.scale.setScalar(1+Math.sin(TT*6)*.08);
  gait(guard,dt,guard.userData.to&&Math.abs(guard.position.x-guard.userData.to)>.05?1.4:0,false); if(guard.userData.to){ const g=guard.position; if(g.x<guard.userData.to-.05){ g.x+=dt*1.3; g.z=lerp(g.z,GZ+3.7,dt); turn(guard,Math.PI/2,dt*6); } else turn(guard,-.5,dt*4); } else turn(guard,clamp(Math.atan2(p.x-guard.position.x,p.z-guard.position.z),-.9,.9),dt*3); 
  malai.position.y=.62+Math.sin(TT*1.5)*.1; turn(malai,Math.hypot(p.x+4.7,p.z-10.9)<6?Math.atan2(p.x+4.7,p.z-10.9):.6,dt*3); malai.userData.sL.rotation.x=malai.userData.sR.rotation.x=-1.05; malai.userData.sL.rotation.z=.42; malai.userData.sR.rotation.z=-.42;
  sins.forEach(s=>{ s.t-=dt; const c=s.c, q=c.position, u=c.userData; let sp=0; /* สัญชีพ = ล้มแล้วฟื้น */
    if(s.st==="walk"){ const d=Math.hypot(s.tx-q.x,s.tz-q.z); if(d>.2){ const nx=q.x+(s.tx-q.x)/d*dt*.75, nz=q.z+(s.tz-q.z)/d*dt*.75; turn(c,Math.atan2(s.tx-q.x,s.tz-q.z),dt*5); if(walkable(nx,nz)&&Math.hypot(nx-p.x,nz-p.z)>.8){ q.x=nx; q.z=nz; sp=.75; } else s.tx=q.x; } else { s.tx=s.hx+(rnd()-.5)*3; s.tz=s.hz+(rnd()-.5)*2.2; } if(s.t<0){ s.st="down"; s.t=3.2; } c.rotation.x=lerp(c.rotation.x,0,dt*4); u.head.rotation.x=.28; }
    else { const k=s.t>2.6?(3.2-s.t)/.6:s.t<1?s.t:1; c.rotation.x=-Math.PI/2*k*k*(3-2*k); q.y=.16*k; if(s.t<0){ s.st="walk"; s.t=5+rnd()*8; q.y=0; } } gait(c,dt,sp); });
  anim.forEach(f=>f(TT)); blobs.forEach(([b,f])=>{ const o=f().position; b.position.x=o.x; b.position.z=o.z; b.position.y=Math.max(.03,groundY(o.x,o.z)+.03); b.visible=LOW||o===malai.position; });
  if(passed){ open=Math.min(1,open+dt*.55); const e=1-(1-open)**3; doors[0].rotation.y=e*1.85; doors[1].rotation.y=-e*1.85; beam.material.opacity=e*.8; steps.forEach((b,i)=>{ const k=clamp(open*2.4-i*.09,0,1); b.position.y=.1+i*.34-(1-k)*2.2; b.scale.setScalar(.001+k); }); if(p.z<GZ-7.6&&mode==="play"){ mode="end"; stopMove(); $("end").classList.add("on"); } }
  const dg=Math.hypot(p.x-guard.position.x,p.z-guard.position.z), dm=Math.hypot(p.x+4.7,p.z-10.9), n=dg<3?"guard":dm<2.6?"malai":null; if(n!==near||$("act").dataset.m!==mode){ near=n; $("act").dataset.m=mode; $("act").classList.toggle("on",!!n&&mode==="play"); $("act").querySelector("span").textContent=n==="guard"?"ตอบคำถาม":"คุย"; }
  key.position.set(p.x-6,13,p.z+8); key.target.position.set(p.x,0,p.z-2);
  const por=C.aspect<1, talk=mode==="talk"||mode==="ask"; let D=por?6.6:7, P=pitch, H=1.15; if(passed&&p.z<GZ+2.5){ const q=clamp((GZ+2.5-p.z)/2.5,0,1); D=lerp(D,3.7,q); P=lerp(P,.13,q); H=lerp(H,1.05,q); }
  if(mode==="title"){ tp.set(Math.sin(TT*.18)*.5,1.35,p.z-3.5); tt.set(0,por?.62:.95,p.z); }
  else if(talk&&near==="guard"){ const g=guard.position; tp.set(1.5,2.1,g.z+(por?6:5.4)); tt.set(0,por?.55:1.1,g.z+.4); }
  else { tp.set(p.x+Math.sin(yaw)*Math.cos(P)*D,p.y+H+Math.sin(P)*D,p.z+Math.cos(yaw)*Math.cos(P)*D); tp.x=clamp(tp.x,-W-.2,W+.2); tt.set(p.x-Math.sin(yaw)*1.6,p.y+H,p.z-Math.cos(yaw)*1.6); }
  const k=snap?1:1-Math.exp(-dt*(talk||mode==="title"?3.4:7)); cp.lerp(tp,k); ct.lerp(tt,k); snap=false; shake=Math.max(0,shake-dt*1.4); C.position.copy(cp); if(shake) C.position.add(tp.set((Math.random()-.5)*.22*shake,(Math.random()-.5)*.22*shake,0)); C.lookAt(ct); fill.position.copy(cp); fill.position.y+=1.5; fill.target.position.copy(ct); fill.intensity=mode==="title"?1.5:1.1; }
let last=0, fc=0, ft=0; function loop(t){ requestAnimationFrame(loop); if(document.hidden||window.__hold) return; const dt=Math.min(.05,(t-last)/1000||.016); const raw=t-last; last=t; if(mode==="ask"&&(fc&3)){ fc++; return; } step(dt); R.render(S,C); fc++;
  /* เครื่องช้า ลดความละเอียดให้เอง */
  if(mode==="play"&&raw<400){ ft=ft?ft*.96+raw*.04:raw; if(fc>120&&fc%90===0&&ft>30&&SCALE>.55){ SCALE*=.82; fit(); if(SCALE<.75) R.shadowMap.enabled=false,key.castShadow=false; } } }
requestAnimationFrame(loop); $("load").remove();
window.__W={step,render:()=>R.render(S,C),info:()=>({mode,near,passed,x:+me.position.x.toFixed(2),z:+me.position.z.toFixed(2),calls:R.info.render.calls,tri:R.info.render.triangles,SCALE}),go:(x,z)=>{auto=route(x,z);},put:(x,z,y=0)=>{me.position.set(x,0,z);yaw=y;snap=true;},act,win,setMe,joy:(x,y)=>{joy={x,y};}};
