const glowTex=(()=>{ const c=document.createElement("canvas"); c.width=c.height=128; const x=c.getContext("2d"), g=x.createRadialGradient(64,64,0,64,64,64); g.addColorStop(0,"rgba(255,255,255,1)"); g.addColorStop(.35,"rgba(255,255,255,.35)"); g.addColorStop(1,"rgba(255,255,255,0)"); x.fillStyle=g; x.fillRect(0,0,128,128); return new THREE.CanvasTexture(c); })();
const glow=(c,s,o)=>{ const m=new THREE.Sprite(new THREE.SpriteMaterial({map:glowTex,color:c,transparent:true,opacity:o,blending:THREE.AdditiveBlending,depthWrite:false,fog:false})); m.scale.set(s,s,1); return m; };
/* ฟ้าไล่สี + เมฆ */
function sky(hor,mid,top,cl,amt){ const v=c=>({value:new THREE.Color(c)}); const m=new THREE.Mesh(new THREE.SphereGeometry(120,24,16),new THREE.ShaderMaterial({side:THREE.BackSide,depthWrite:false,uniforms:{t:TIME,a:v(hor),b:v(mid),c:v(top),d:v(cl),k:{value:amt}},vertexShader:`varying vec3 p;void main(){p=normalize(position);gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}`,fragmentShader:`uniform float t,k;uniform vec3 a,b,c,d;varying vec3 p;${NOISE}void main(){float h=p.y;vec3 q=mix(a,b,smoothstep(-.02,.22,h));q=mix(q,c,smoothstep(.2,.75,h));float n=fb(vec2(atan(p.x,-p.z)*3.2+t*.01,h*8.));q=mix(q,d,smoothstep(.48,.74,n)*k*(1.-smoothstep(.25,.7,h)));gl_FragColor=vec4(q,1.);}`})); m.renderOrder=-1; return m; }
/* ทางเดินตามเส้นโค้ง */
function ribbon(cv,w,y,c1,c2,edge){ const N=110,P=[],K=[],I=[],a=new THREE.Color(),X=[-1,-.86,-.84,.84,.86,1]; for(let i=0;i<=N;i++){ const p=cv.getPointAt(i/N),t=cv.getTangentAt(i/N); X.forEach((u,j)=>{ P.push(p.x-t.z*u*w,y+(j===1||j===4?.05:j===0||j===5?-.12:0),p.z+t.x*u*w); a.set(j<2||j>3?edge:(i%2?c1:c2)); K.push(a.r,a.g,a.b); }); if(i<N) for(let j=0;j<5;j++){ const q=i*6+j; I.push(q,q+1,q+6,q+1,q+7,q+6); } }
  const g=new THREE.BufferGeometry(); g.setAttribute("position",new THREE.Float32BufferAttribute(P,3)); g.setAttribute("color",new THREE.Float32BufferAttribute(K,3)); g.setIndex(I); g.computeVertexNormals(); const m=new THREE.Mesh(g,new THREE.MeshStandardMaterial({vertexColors:true,roughness:.85,side:THREE.DoubleSide})); m.receiveShadow=true; return m; }
const curve=pts=>new THREE.CatmullRomCurve3(pts.map(p=>new THREE.Vector3(p[0],0,p[1])),false,"catmullrom",.4);
function specks(G,n,col,box,sz,up){ const a=new Float32Array(n*3),b=new Float32Array(n); for(let i=0;i<n;i++){ a.set([(rnd()-.5)*box[0],rnd()*8,box[2]-rnd()*box[1]],i*3); b[i]=rnd(); } const g=new THREE.BufferGeometry(); g.setAttribute("position",new THREE.BufferAttribute(a,3)); g.setAttribute("s",new THREE.BufferAttribute(b,1)); const p=new THREE.Points(g,new THREE.ShaderMaterial({transparent:true,depthWrite:false,uniforms:{t:TIME,pr:{value:PR},c:{value:new THREE.Color(col)}},vertexShader:`attribute float s;uniform float t,pr;varying float a;void main(){vec3 p=position;p.y=mod(p.y+t*(${up?".25":"-.4"}-s*${up?"-.2":".3"}),8.);p.x+=sin(t*.7+s*30.)*.6;a=smoothstep(0.,1.,p.y)*(1.-smoothstep(6.,8.,p.y));vec4 v=modelViewMatrix*vec4(p,1.);gl_PointSize=(${sz}.+s*${sz}.)*pr/-v.z;gl_Position=projectionMatrix*v;}`,fragmentShader:`uniform vec3 c;varying float a;void main(){vec2 q=gl_PointCoord-.5;float d=length(q*vec2(1.,1.5));gl_FragColor=vec4(c,smoothstep(.5,.3,d)*a*.9);}`})); p.frustumCulled=false; G.add(p); }
const GMAT=()=>new THREE.MeshStandardMaterial({vertexColors:true,roughness:.9});

/* ---------- ทางสอบ: เส้นทางแห่งธรรม ---------- */
function road(){
  seed=11; const G=new THREE.Group(), Z=[-8,-17,-26,-35,-44], px=z=>Math.sin(z*.13)*1.9;
  const pts=[]; for(let z=2;z>=-58;z-=3) pts.push([px(z),z]); const cv=curve(pts);
  G.add(sky("#ffe3b0","#a9dcf0","#4a9fd8","#ffffff",.85));
  { const g=new THREE.PlaneGeometry(90,110,45,55); g.rotateX(-Math.PI/2); g.translate(0,0,-26); const p=g.attributes.position, c=new Float32Array(p.count*3), a=new THREE.Color(), b=new THREE.Color("#a9c95a"); for(let i=0;i<p.count;i++){ const d=Math.abs(p.getX(i)-px(p.getZ(i))); if(d>5) p.setY(i,Math.min(3.5,(d-5)*.09)*(.6+.8*Math.sin(p.getX(i)*.4+p.getZ(i)*.23)**2)); a.set("#6fae4a").lerp(b,rnd()*.7); c.set([a.r,a.g,a.b],i*3); } g.setAttribute("color",new THREE.BufferAttribute(c,3)); g.computeVertexNormals(); const m=new THREE.Mesh(g,GMAT()); m.position.y=-.06; m.receiveShadow=true; G.add(m); }
  G.add(ribbon(cv,1.55,.02,"#d58a5a","#c97b4c","#f3e3c0"));
  const g=[], leaf=["#3f8a3c","#58a344","#75b84a","#4a9a52"];
  const tree=(x,z,s)=>{ g.push(cyl(.13*s,.24*s,1.8*s,"#7a5234",[x,.9*s,z],[1,1,1],[0,0,.05],8)); [[0,2.5,0,1.05],[-.75,2.1,.2,.75],[.8,2.2,-.1,.8],[.1,3.15,-.2,.75],[.15,2.05,.6,.7]].forEach(([a,b,c,r],i)=>g.push(sph(r*s,leaf[(i+(Math.abs(x*7)|0))%4],[x+a*s,b*s,z+c*s],[1,.85,1],[0,0,0],12))); };
  for(let z=0;z>-58;z-=4.6) for(const s of [-1,1]){ const x=px(z)+s*(5.4+rnd()*3.5); if(!(z<-48&&Math.abs(x)<5)) tree(x,z+rnd()*2,.95+rnd()*.5); }
  for(let i=0;i<70;i++){ const z=2-rnd()*56, s=rnd()<.5?-1:1, x=px(z)+s*(2.1+rnd()*2.6); if(i%3) g.push(sph(.14+rnd()*.16,leaf[i%4],[x,.08,z],[1.2,.7,1],[0,0,0],8)); else g.push(cyl(.012,.012,.26,"#3f8a3c",[x,.13,z],[1,1,1],[0,0,0],4), sph(.075,["#ff8fa8","#ffd04a","#ffffff","#f4762f"][i%4],[x,.29,z],[1,.6,1],[0,0,0],7)); }
  /* ธงและโคมริมทาง */
  for(let z=-3.6;z>-50;z-=9) for(const s of [-1,1]){ const x=px(z)+s*2.05; g.push(cyl(.035,.045,2.5,"#8a5a34",[x,1.25,z],[1,1,1],[0,0,0],7), sph(.07,"#f3c860",[x,2.55,z]), box(.02,.02,.62,"#8a5a34",[x,2.35,z+.29]), box(.02,1.1,.5,s>0?"#ffc93a":"#ff9a3a",[x,1.76,z+.32],[0,.06,0]), cone(.25,.22,s>0?"#ffc93a":"#ff9a3a",[x,1.12,z+.32],[Math.PI,Math.PI/4,0],4,[.1,1,1.4])); }
  /* ศาลา */
  const sala=(x,z,r)=>{ const l=[]; l.push(box(3,.3,2.4,"#e9dcc4",[0,.15,0]), box(2.7,.1,2.1,"#c98a5a",[0,.35,0])); for(const a of [-1,1]) for(const b of [-1,1]) l.push(cyl(.09,.1,1.7,"#a3311f",[a*1.15,1.2,b*.85],[1,1,1],[0,0,0],10), tor(.1,.02,"#f3c860",[a*1.15,2,b*.85],[Math.PI/2,0,0]));
    [[3.6,.95,2.15],[2.6,.8,2.75]].forEach(([w,h,y],i)=>{ const k=new THREE.CylinderGeometry(.02,1,1,4,1); k.rotateY(Math.PI/4); l.push(put(k,i?"#d8622c":"#c14a22",[0,y+h/2-.05,0],[w*.72,h,w*.58])); }); l.push(cone(.09,.8,"#f3c860",[0,3.75,0],[0,0,0],8)); for(const a of [-1,1]) for(const b of [-1,1]) l.push(cone(.07,.42,"#f3c860",[a*1.8,2.25,b*1.45],[b*.3,0,-a*.5],6)); const q=mergeGeometries(l); q.rotateY(r); q.translate(x,0,z); g.push(q); };
  sala(px(-14)-5,-13.5,1.2); sala(px(-31)+5.1,-30.5,-1.25); sala(px(-40)-5.2,-40,1.2);
  /* เจดีย์ปลายทาง */
  { const X=px(-64),Y=-66,l=[], w="#fff6e2", au="#f3c860"; l.push(box(9,.5,9,"#e9dcc4",[0,.25,0]), box(7,.6,7,w,[0,.75,0])); [[2.9,.45],[2.55,.4],[2.2,.4]].reduce((y,[r,h])=>{ l.push(cyl(r,r+.1,h,w,[0,y+h/2,0],[1,1,1],[0,0,0],32), tor(r+.02,.06,au,[0,y+h,0],[Math.PI/2,0,0])); return y+h; },1.05);
    l.push(put(new THREE.LatheGeometry([[2,0],[1.95,.5],[1.75,1.2],[1.4,1.8],[.95,2.2],[.7,2.35]].map(p=>new THREE.Vector2(...p)),32),"#f6cf6e",[0,2.3,0]), box(1.3,.5,1.3,au,[0,4.85,0])); for(let i=0;i<9;i++) l.push(cyl(.5-i*.05,.54-i*.05,.2,i%2?au:"#ffe08a",[0,5.2+i*.2,0],[1,1,1],[0,0,0],20)); l.push(cone(.12,1.8,au,[0,7.8,0],[0,0,0],12)); for(const a of [-1,1]) for(const b of [-1,1]) l.push(cone(.32,1.7,w,[a*3.6,1.7,b*3.6],[0,0,0],10), cone(.09,.9,au,[a*3.6,2.8,b*3.6],[0,0,0],8));
    const q=mergeGeometries(l); q.translate(X,0,Y); g.push(q); const gl=glow("#ffe6a8",16,.5); gl.position.set(X,5,Y-1); G.add(gl); }
  G.add(mesh(g,GMAT()));
  { const l=[]; for(let i=0;i<16;i++){ const x=-60+i*8; l.push(sph(9+rnd()*5,["#7fb58a","#94c4a4","#6da67c"][i%3],[x,-2.5,-88-rnd()*10],[1,.75+rnd()*.4,.6],[0,0,0],14)); } G.add(mesh(l,GMAT(),false)); }
  specks(G,LOW?25:70,"#ffd0dc",[16,62,3],22,false);
  /* ผู้ถามริมทาง */
  const W1={kind:"npc"}, who=[["ผู้เฒ่าแห่งชมพูทวีป",{...W1,skin:"#c99466",shirt:"#8fae52",skirt:"#6b8f3a",hair:"#e9e4da",beard:true,brow:"#d8d2c6"}],["พระเถระผู้เป็นอาจารย์",{kind:"monk",skin:"#d9a878",robe:"#d9721c",robe2:"#a94f10",stubble:"#8f7a6c",glasses:true}],["บุตรเศรษฐีหนุ่ม",{...W1,skin:"#e8bf94",shirt:"#7b4fa0",skirt:"#5a3680",cap:"#e2b24a",sash:"#f3c860"}],["พระอุปัชฌาย์",{kind:"monk",skin:"#c99266",robe:"#e98a28",robe2:"#bd6414",stubble:"#8f7a6c"}],["หญิงชาวบ้าน",{...W1,skin:"#dcae80",shirt:"#f0b84a",skirt:"#c0504d",hair:"#24160c",long:true,sash:"#fff1cf"}]];
  const npcs=who.map(([n,o],i)=>{ const c=chibi({...o,size:1.42}), s=i%2?1:-1, z=Z[i]-1.75; c.position.set(px(z)+s*.95,0,z); c.rotation.y=-s*.35; c.userData.home=c.rotation.y; c.userData.wai=o.kind!=="monk"; G.add(c); return {o:c,n,side:-s}; });
  return {G,cv,npcs,at:Z.map(z=>[px(z)-(npcs[Z.indexOf(z)].side)*-.35,z]),end:[px(-56),-56],name:"เส้นทางแห่งธรรม",env:{bg:"#a9dcf0",fog:["#cfe6dc",26,84],hemi:["#fff6e0","#8fae6a",1.55],key:["#ffeccb",2.7,-6,13,8],rim:["#ffd9a0",.6],ex:1.02},y:()=>0,
    tick(dt){ npcs.forEach(({o})=>{ const u=o.userData; gait(o,dt,0,false); const k=u.hi=lerp(u.hi||0,u.wai&&dist(o)<3.6?1:0,dt*5); u.sL.rotation.x=u.sR.rotation.x=-1.05*k; u.sL.rotation.z=-.12+.55*k; u.sR.rotation.z=.12-.55*k; turn(o,dist(o)<4.5?face(o):u.home,dt*4); }); }};
}

/* ---------- สวรรค์ชั้นที่ 1 จาตุมหาราชิกา ---------- */
function heaven(){
  seed=23; const G=new THREE.Group(), px=z=>Math.sin(z*.17+.4)*1.5, pts=[]; for(let z=2;z>=-27;z-=3) pts.push([px(z)*clamp((z+24)/8,0,1),z]); const rb=curve(pts), cv=curve([...pts,[0,-28],[0,-31],[0,-34],[0,-37],[0,-41]]), GZ=-29;
  const Xz=z=>px(z)*clamp((z+24)/8,0,1);
  G.add(sky("#ffd9b8","#ffe9d2","#6fb2e6","#ffffff",.95));
  G.add(ribbon(rb,1.6,.02,"#fff8ea","#f6ead2","#f3c860"));
  const c=[]; for(let i=0;i<(LOW?60:110);i++){ const z=5-rnd()*50, s=rnd()<.5?-1:1, x=(z>-31?Xz(z):0)+s*(2.9+rnd()**1.4*15), r=.7+rnd()*1.5; c.push(sph(r,["#ffffff","#fff4ec","#ffe9e4","#eef5ff"][i%4],[x,-.5-rnd()*.8,z],[1.5,.72,1.1],[0,0,0],12)); }
  for(let z=4;z>-46;z-=2.6) for(const x of [-1,1]) c.push(sph(1.1,"#ffffff",[Xz(Math.max(z,-27))+x*1.7,-1.02,z],[1.3,.7,1.4],[0,0,0],12));
  for(let i=0;i<14;i++) c.push(sph(4+rnd()*4,i%2?"#ffffff":"#ffeee4",[-52+i*8,-3,-56-rnd()*12],[1.5,.8,.7],[0,0,0],14));
  const cm=new THREE.MeshStandardMaterial({vertexColors:true,roughness:1,emissive:"#ffe9dc",emissiveIntensity:.22}); const cl=mesh(c,cm,false); G.add(cl);
  const g=[], au="#f3c860", w="#fff8ea";
  /* เสาบัวริมทาง */
  for(let z=-1.5;z>-24;z-=4.4) for(const s of [-1,1]){ const x=Xz(z)+s*2.05; g.push(cyl(.2,.26,.3,au,[x,.12,z],[1,1,1],[0,0,0],12), cyl(.1,.13,1.15,w,[x,.8,z],[1,1,1],[0,0,0],12), tor(.13,.03,au,[x,1.35,z],[Math.PI/2,0,0])); for(let j=0;j<2;j++) for(let i=0;i<7;i++){ const a=i/7*TAU+j*.45; g.push(sph(.12,j?"#ffd3df":"#f79ab6",[x+Math.cos(a)*(.17-j*.06),1.48+j*.08,z+Math.sin(a)*(.17-j*.06)],[.7,1,.7],[Math.sin(a)*.5,0,-Math.cos(a)*.5],7)); } g.push(sph(.09,"#fff1a8",[x,1.62,z])); }
  /* วิมาน */
  const vim=(x,y,z,k)=>{ const l=[]; l.push(cyl(3.3,3.6,.5,w,[0,.25,0],[1,1,1],[0,0,0],32), tor(3.35,.09,au,[0,.5,0],[Math.PI/2,0,0])); for(const a of [-1,1]) for(const b of [-1,1]) l.push(cyl(.17,.2,2.7,w,[a*1.9,1.85,b*1.3],[1,1,1],[0,0,0],14), tor(.2,.05,au,[a*1.9,.65,b*1.3],[Math.PI/2,0,0]), tor(.2,.05,au,[a*1.9,3.05,b*1.3],[Math.PI/2,0,0]));
    [[5.2,1.1,3.15],[3.9,1,3.95],[2.7,.95,4.7],[1.6,.9,5.4]].forEach(([r,h,q],i)=>{ const t=new THREE.CylinderGeometry(.18,1,1,4,1); t.rotateY(Math.PI/4); l.push(put(t,i%2?"#e2683c":"#cf4a34",[0,q+h/2,0],[r*.68,h,r*.55]), box(r*.98,.12,r*.79,au,[0,q,0])); for(const a of [-1,1]) for(const b of [-1,1]) l.push(cone(.09,.55,au,[a*r*.49,q+.25,b*r*.39],[b*.3,0,-a*.5],6)); }); l.push(cone(.18,1.9,au,[0,7,0],[0,0,0],12)); const q=mergeGeometries(l); q.scale(k,k,k); q.translate(x,y,z); g.push(q); };
  vim(-10,.6,-24,.75); vim(10.5,1.2,-31,.9); vim(-13,2.4,-42,1);
  /* ซุ้มประตูทอง */
  for(const s of [-1,1]){ g.push(box(1,.4,1,au,[s*2.1,.2,GZ+2]), cyl(.28,.34,3.4,w,[s*2.1,2.1,GZ+2],[1,1,1],[0,0,0],18), tor(.33,.07,au,[s*2.1,.55,GZ+2],[Math.PI/2,0,0]), tor(.33,.07,au,[s*2.1,3.6,GZ+2],[Math.PI/2,0,0]), cone(.16,.9,au,[s*2.1,4.9,GZ+2],[0,0,0],8)); } g.push(box(5.4,.4,.8,w,[0,4,GZ+2]), box(5.7,.12,.95,au,[0,4.24,GZ+2]), box(3.4,.4,.7,w,[0,4.5,GZ+2]), box(3.6,.1,.8,au,[0,4.74,GZ+2]), box(1.7,.4,.6,w,[0,5,GZ+2]), cone(.2,1.3,au,[0,5.85,GZ+2],[0,0,0],10));
  G.add(mesh(g,new THREE.MeshStandardMaterial({vertexColors:true,roughness:.5,metalness:.08})));
  const st=[]; { const m=new THREE.MeshStandardMaterial({color:"#ffe2a0",emissive:"#e8a94a",emissiveIntensity:.3,roughness:.5}); for(let i=0;i<18;i++){ const b=new THREE.Mesh(new THREE.BoxGeometry(2.8,.24,.78),m); b.position.set(0,-3,GZ+.6-i*.72); b.castShadow=b.receiveShadow=true; G.add(b); st.push(b); } }
  const bm=glow("#fff0c0",15,0); bm.position.set(0,6,GZ-10); G.add(bm);
  specks(G,LOW?40:110,"#ff9dba",[18,38,3],30,false); specks(G,LOW?20:50,"#fff3b8",[18,38,3],14,true);
  const D=(o,x,z,s)=>{ const d=chibi({kind:"deva",size:s,...o}); d.position.set(x,.02,z); d.userData.y=.02; G.add(d); const h=glow("#fff0b0",2.2,.3); h.position.set(0,.95,-.2); d.add(h); return d; };
  const gd=D({skin:"#f0c9a0",robe:"#2f8a6a",robe2:"#e0483a"},Xz(-19)+.95,-20.4,1.75), a=D({skin:"#f3d3b0",robe:"#e0698a",robe2:"#7fc4e0"},Xz(-8)-3.4,-8,1.35), b=D({skin:"#eec49a",robe:"#5a8fd0",robe2:"#f3c860"},Xz(-13)+3.4,-13,1.35);
  let on=0; const o={G,cv,npcs:[{o:gd,n:"เทพบุตรผู้เฝ้าประตู",side:-1}],at:[[Xz(-18.2),-18.2]],end:[0,-36.5],name:"ชั้นที่ 1 · จาตุมหาราชิกา",open:false,GZ,env:{bg:"#cfe3f2",fog:["#ffe9da",22,72],hemi:["#ffffff","#ffd9c4",1.7],key:["#fff0d4",2.2,-6,13,8],rim:["#ffc9a0",.8],ex:.86},y:(x,z)=>o.open&&z<GZ+.9?clamp((GZ+.9-z)/.72*.34+.2,0,9):0,
    tick(dt){ cl.position.x=Math.sin(TT*.15)*.25; [gd,a,b].forEach((d,i)=>{ const u=d.userData; gait(d,dt,0,false); if(i) d.position.y=.35+Math.sin(TT*1.3+i*2)*.14; const k=dist(d)<5||i?1:.6; u.sL.rotation.x=u.sR.rotation.x=-1.1*k; u.sL.rotation.z=.43*k; u.sR.rotation.z=-.43*k; turn(d,face(d),dt*3); }); if(o.open){ gd.position.x=Math.min(3.1,gd.position.x+dt*2); on=Math.min(1,on+dt*.6); bm.material.opacity=on*.6*clamp((me.position.z-GZ+9)/9,0,1); st.forEach((s,i)=>{ const k=clamp(on*2.6-i*.09,0,1); s.position.y=.02+i*.34-(1-k)*3; s.scale.setScalar(.001+k); }); } else st.forEach(s=>s.scale.setScalar(.001)); }};
  return o;
}
