/* ---------- คุมเกม ---------- */
let TT=0, mode="title", ST=null, s=0, goal=0, arrive=null, talk=null, vel=0, boost=1, L=1, us=[], shake=0, snap=true, off=0, offT=0, yaw=0, VK=0;
const LOOK={ tm:{kind:"tm",shirt:"#3f7f9c",pants:"#4c3b57",scarf:"#e8a33a"}, tf:{kind:"tf",shirt:"#b9507a",pants:"#3d4a6b",scarf:"#f0c561"}, m:{kind:"monk",robe:"#e07b1f",robe2:"#b95c12",stubble:"#9b8272"}, f:{kind:"nun",robe:"#e9963a",robe2:"#c0701f",stubble:"#a88e7e"} };
let me=null; function setMe(g){ const o=me; me=chibi({...LOOK[g],skin:SKINS[g==="m"?1:0]}); if(o){ me.position.copy(o.position); me.rotation.copy(o.rotation); S.remove(o); } S.add(me); }
const dist=o=>Math.hypot(me.position.x-o.position.x,me.position.z-o.position.z), face=o=>Math.atan2(me.position.x-o.position.x,me.position.z-o.position.z);
const turn=(o,a,k)=>{ let d=(a-o.rotation.y+Math.PI)%TAU; if(d<0) d+=TAU; o.rotation.y+=(d-Math.PI)*clamp(k,0,1); };
const uAt=([x,z])=>{ let b=0,m=1e9; for(let i=0;i<=600;i++){ const p=ST.cv.getPointAt(i/600), d=Math.hypot(p.x-x,p.z-z); if(d<m){m=d;b=i/600;} } return b*L; };
const NAMES={hell:()=>hell(),heaven:()=>heaven(),road:()=>road()};
function load(n){ if(ST){ S.remove(ST.G); ST.G.traverse(o=>{ o.geometry&&o.geometry.dispose(); const m=o.material; if(m&&m!==CHAR&&m!==ROCK&&m!==PROP&&m!==lava){ m.map&&m.map!==glowTex&&m.map.dispose(); m.emissiveMap&&m.emissiveMap.dispose(); m.dispose(); } }); }
  ST=NAMES[n](); S.add(ST.G); L=ST.cv.getLength(); const e=ST.env; S.background=new THREE.Color(e.bg); S.fog.color.set(e.fog[0]); S.fog.near=e.fog[1]; S.fog.far=e.fog[2]; fogU.fc.value.set(e.fog[0]); hemi.color.set(e.hemi[0]); hemi.groundColor.set(e.hemi[1]); hemi.intensity=e.hemi[2]; key.color.set(e.key[0]); key.intensity=e.key[1]; ST.kp=e.key.slice(2); rim.color.set(e.rim[0]); rim.intensity=e.rim[1]; if(R) R.toneMappingExposure=e.ex;
  document.body.dataset.st=n; $("lvN").textContent=ST.name; place(0); }
function place(v){ s=goal=v; vel=0; const p=ST.cv.getPointAt(clamp(s/L,0,1)), t=ST.cv.getTangentAt(clamp(s/L,0,1)); me.position.set(p.x,ST.y(p.x,p.z),p.z); me.rotation.set(0,Math.atan2(t.x,t.z),0); yaw=me.rotation.y; talk=null; snap=true; }
/* เดินไปยังจุดหมายเอง: คืนสัญญาว่าเดินถึงแล้ว · ปิดฉาก = ไปถึงทันที */
const walk=to=>new Promise(r=>{ talk=null; mode="walk"; goal=uAt(to); $("skip").classList.add("on"); const f=()=>{ arrive=null; mode="stand"; boost=1; $("skip").classList.remove("on"); r(); }; if(VIEW==="off"){ place(goal); f(); } else arrive=f; });
const later=ms=>new Promise(r=>setTimeout(r,ms));
const fade=async(c,txt)=>{ const f=$("fade"); f.style.background=c; f.style.color=c==="#fff6e0"?"#7a4210":"#ffe2b0"; f.textContent=txt; f.classList.add("on"); await later(700); return async()=>{ await later(txt?700:80); f.classList.remove("on"); }; };
const toast=t=>{ const e=$("toast"); e.textContent=t; e.classList.add("on"); clearTimeout(toast.t); toast.t=setTimeout(()=>e.classList.remove("on"),1500); };
const esc=t=>String(t).replace(/[&<>"]/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]));
const shuf=a=>{ a=a.slice(); for(let i=a.length-1;i>0;i--){ const j=Math.random()*(i+1)|0; [a[i],a[j]]=[a[j],a[i]]; } return a; };

/* ---------- แผ่นคำถาม ---------- */
const sheet=$("sheet"); let timer=0;
function open_(html){ sheet.innerHTML=html; sheet.scrollTop=0; sheet.classList.add("on"); off=sheet.offsetHeight; }
function close_(){ sheet.classList.remove("on"); clearInterval(timer); off=0; if(document.activeElement) document.activeElement.blur(); }
function clock(sec,end){ const t0=Date.now(); clearInterval(timer); const f=()=>{ const r=Math.max(0,sec-(Date.now()-t0)/1000), b=$("bar"); if(!b) return clearInterval(timer); b.style.width=r/sec*100+"%"; b.parentNode.classList.toggle("hot",r<15); $("tm").textContent=(r/60|0)+":"+String(Math.floor(r%60)).padStart(2,"0"); if(r<=0){ clearInterval(timer); end(); } }; f(); timer=setInterval(f,250); }
const head=(who,k)=>`<div class="who"><b>${esc(who)}</b><span>${k}</span></div><div class="tm"><i><b id="bar"></b></i><span id="tm"></span></div>`;
/* ปรนัย: แตะเลือกแล้วกดยืนยัน (กติกาเดิมของหน้าสอบ) */
const askMC=(who,q,k,sec=75)=>new Promise(res=>{ mode="ask"; const o=shuf(q.o.map((t,i)=>({t,ok:i===0}))); let sel=-1; open_(head(who,k)+`<div class="tx">${esc(q.q)}</div><div class="ops">${o.map((x,i)=>`<button class="op" data-i="${i}"><span>${"กขคง"[i]}</span>${esc(x.t)}</button>`).join("")}</div><button class="bt" id="ok" disabled>แตะเลือกคำตอบก่อน</button>`);
  const end=()=>{ clearInterval(timer); res({ok:sel>=0&&o[sel].ok,sel,o}); }; sheet.querySelectorAll(".op").forEach(b=>b.onclick=()=>{ sel=+b.dataset.i; sheet.querySelectorAll(".op").forEach(x=>x.classList.toggle("on",x===b)); $("ok").disabled=false; $("ok").textContent="ยืนยันคำตอบ"; }); $("ok").onclick=end; clock(sec,end); });
const askW=(who,q,k,sec)=>new Promise(res=>{ mode="ask"; open_(head(who,k)+`<div class="tx">${esc(q)}</div><textarea id="ans" maxlength="900" placeholder="พิมพ์คำตอบ 2–4 บรรทัด" autocomplete="off" spellcheck="false"></textarea><div id="err"></div><button class="bt" id="ok">ส่งคำตอบ</button>`);
  const t=$("ans"), end=f=>{ if(!f&&t.value.replace(/\s/g,"").length<20){ $("err").textContent="เขียนเป็นประโยค อย่างน้อย 20 ตัวอักษร"; return; } clearInterval(timer); res(t.value.trim()); }; ["paste","drop"].forEach(e=>t.addEventListener(e,v=>{ v.preventDefault(); $("err").textContent="ต้องพิมพ์เอง วางข้อความไม่ได้"; })); $("ok").onclick=()=>end(false); clock(sec,()=>end(true)); });
const card=(who,html,btns)=>new Promise(res=>{ open_(`${who?`<div class="who"><b>${esc(who)}</b></div>`:""}<div class="tx">${html}</div>${btns.map((b,i)=>`<button class="bt${i?" gh":""}" data-i="${i}">${b}</button>`).join("")}`); sheet.querySelectorAll(".bt").forEach(b=>b.onclick=()=>{ close_(); res(+b.dataset.i); }); });
if(window.visualViewport){ const v=visualViewport, f=()=>{ const k=Math.max(0,innerHeight-v.height-v.offsetTop); sheet.style.bottom=(k>80?k:0)+"px"; sheet.style.maxHeight=(k>80?v.height*.96:innerHeight*.8)+"px"; }; v.addEventListener("resize",f); v.addEventListener("scroll",f); }
const dots=(n,res)=>$("dots").innerHTML=Array.from({length:n},(_,i)=>`<i class="${res[i]===undefined?"":res[i]===true?"ok":res[i]===false?"no":"done"}"></i>`).join("");

/* ---------- ข้อตัวอย่าง (แต่งขึ้นใหม่ ไม่ใช่ข้อสอบจริง) ข้อแรกในรายการคือข้อถูก หน้าจอสลับให้เอง ---------- */
const EX=[ {q:"สังเวชนียสถานแห่งใดเป็นสถานที่ตรัสรู้ของพระพุทธเจ้า",o:["พุทธคยา","ลุมพินีวัน","สารนาถ","กุสินารา"]},
 {q:"แป้งอ่านหนังสือวันละ 1 ชั่วโมงทุกวัน ไม่หักโหมและไม่ปล่อยปละ การกระทำนี้ใกล้เคียงกับหลักใด",o:["มัชฌิมาปฏิปทา","กามสุขัลลิกานุโยค","อัตตกิลมถานุโยค","อนัตตา"]},
 {q:"ใครเป็นผู้ถวายข้าวมธุปายาสก่อนวันตรัสรู้",o:["นางสุชาดา","นางวิสาขา","นางกีสาโคตมี","พระนางมหาปชาบดี"]},
 {q:"เพื่อนได้รางวัลที่ 1 เต้ดีใจด้วยจากใจจริง ไม่อิจฉา ตรงกับพรหมวิหารข้อใด",o:["มุทิตา","เมตตา","กรุณา","อุเบกขา"]} ];
const EXW="เล่าเหตุการณ์ 1 ครั้งที่นักเรียนเคยผัดวันประกันพรุ่ง แล้วบอกว่าถ้ามีสติในตอนนั้นจะทำต่างไปอย่างไร";
const HQ=[ {q:"พระภิกษุรูปแรกในพระพุทธศาสนาคือใคร",o:["พระอัญญาโกณฑัญญะ","พระสารีบุตร","พระอานนท์","พระมหากัสสปะ"],e:"ท่านเป็นหนึ่งในปัญจวัคคีย์ ได้ดวงตาเห็นธรรมเมื่อฟังปฐมเทศนา"},
 {q:"น้องทำของรักของพี่พัง พี่ให้อภัยและไม่เก็บมาโกรธ พี่ให้ทานแบบใด",o:["อภัยทาน","อามิสทาน","ธรรมทาน","สังฆทาน"],e:"อภัยทานคือการให้อภัย ไม่ผูกโกรธ"},
 {q:"ฆราวาสธรรมข้อใดหมายถึงความจริงใจ ซื่อสัตย์ต่อกัน",o:["สัจจะ","ทมะ","ขันติ","จาคะ"],e:"ทมะคือฝึกตน ขันติคืออดทน จาคะคือเสียสละ"},
 {q:"ฝนชอบวาดรูปจึงอยากฝึกทุกวันด้วยใจรัก จุดเริ่มต้นนี้คืออิทธิบาทข้อใด",o:["ฉันทะ","วิริยะ","จิตตะ","วิมังสา"],e:"ฉันทะคือความพอใจรักในสิ่งที่ทำ"},
 {q:"เตมียชาดกเด่นในบารมีข้อใด",o:["เนกขัมมบารมี","ทานบารมี","ปัญญาบารมี","วิริยบารมี"],e:"พระเตมีย์สละราชสมบัติออกบวช จึงเด่นด้านเนกขัมมะ"},
 {q:"เมืองพาราณสีตั้งอยู่ริมแม่น้ำใด",o:["คงคา","สินธุ","พรหมบุตร","โคธาวรี"],e:"พาราณสีอยู่ริมแม่น้ำคงคา ใกล้สารนาถที่แสดงปฐมเทศนา"} ];
const VQ="เลือกความดี 1 อย่างที่ทำได้ที่โรงเรียนโดยไม่ใช้เงิน บอกว่าจะทำอย่างไร และคนรอบข้างจะได้อะไร";

/* ---------- เส้นเรื่อง ---------- */
const at=(i)=>{ talk=ST.npcs[i]; return ST.npcs[i].n; };
async function exam(){ const r=[]; load("road"); $("hud").classList.add("on"); dots(5,r); toast("ตัวละครเดินเอง แตะจอเพื่อเดินเร็วขึ้น");
  for(let i=0;i<5;i++){ await walk(ST.at[i]); const w=at(i); if(i<4){ const a=await askMC(w,EX[i],`ข้อ ${i+1}/5`); r[i]=a.ok; } else { await askW(w,EXW,"ข้อ 5/5 · ข้อเขียน",600); r[i]="w"; } dots(5,r.map(()=>"done")); close_(); toast(i<4?"บันทึกคำตอบแล้ว":"ส่งแล้ว รอครูตรวจ"); }
  await walk(ST.end); const n=r.filter(x=>x===true).length, up=n>=3; dots(5,r.map(x=>x==="w"?"done":x)); mode="stand";
  const k=await card("",`<div class="score"><b>${n}/4</b><span>ปรนัย (ข้อเขียนรอครูตรวจ)</span></div>${up?"ผ่านเกณฑ์ขึ้นสวรรค์ รับโอกาสทำโบนัส":"ต่ำกว่า 60% ต้องไต่ขึ้นจากนรกก่อน"}`,up?["ขึ้นสวรรค์","ครูขอดูด่านนรกแทน"]:["ลงไปแก้ตัวในนรก","ครูขอดูด่านสวรรค์แทน"]); return (k===0)===up?doHeaven():doHell(); }
async function doHell(){ shake=1; const f=await fade("#2a0b07","ตกนรกขุมที่ 1"); load("hell"); $("hud").classList.add("on"); let pool=shuf(HQ), round=0; dots(3,[]); await f();
  await walk(ST.malaiAt); talk=ST.malai; await card("พระมาลัย","ขุมนี้มี 3 ข้อ ตอบถูก 2 ข้อขึ้นไป ประตูจะเปิด ถ้าไม่ถึงต้องเริ่มขุมนี้ใหม่ด้วยข้ออื่น",["ออกเดิน"]);
  for(;;){ const r=[]; dots(3,r); if(pool.length<3) pool=shuf(HQ); const qs=pool.splice(0,3); for(let i=0;i<3;i++){ await walk(ST.at[i]); const w=at(i), a=await askMC(w,qs[i],`ข้อ ${i+1}/3`); r[i]=a.ok; dots(3,r); if(!a.ok) shake=.8;
      await reveal(a,qs[i].e); }
    if(r.filter(x=>x).length>=2) break;
    talk=ST.npcs[2]; await card("นายนิรยบาลผู้เฝ้าขุม 1",`ถูก ${r.filter(x=>x).length} จาก 3 ข้อ ยังไม่พอ กลับไปเริ่มใหม่ คราวนี้ข้าจะเปลี่ยนคำถาม`,["เริ่มขุมนี้ใหม่"]); const g=await fade("#2a0b07",""); place(uAt(ST.malaiAt)); await g(); }
  talk=ST.npcs[2]; await card("นายนิรยบาลผู้เฝ้าขุม 1","เจ้าผ่านขุมนี้แล้ว ขึ้นบันไดไปเถิด",["ขึ้นบันได"]); ST.open=true; talk=null; await later(VIEW==="off"?0:900); await walk(ST.end);
  const k=await card("","<b>พ้นขุมที่ 1 แล้ว</b><br>ในเกมจริงบันไดนี้พาไปขุมถัดไป จนกลับถึงโลกมนุษย์",["ไปดูด่านสวรรค์","เริ่มใหม่ตั้งแต่ต้น"]); return k?location.reload():doHeaven(); }
const reveal=(a,e)=>new Promise(res=>{ clearInterval(timer); sheet.querySelectorAll(".op").forEach((b,i)=>{ b.disabled=true; b.classList.remove("on"); if(a.o[i].ok) b.classList.add("yes"); else if(i===a.sel) b.classList.add("bad"); }); const k=$("ok"); k.insertAdjacentHTML("beforebegin",`<div class="ex"><b class="${a.ok?"g":"r"}">${a.ok?"ถูกต้อง":a.sel<0?"หมดเวลา":"ยังไม่ถูก"}</b> ${esc(e)}</div>`); k.disabled=false; k.textContent="เดินต่อ"; k.onclick=()=>{ close_(); res(); }; off=sheet.offsetHeight; sheet.scrollTop=9999; });
async function doHeaven(){ const f=await fade("#fff6e0","ขึ้นสวรรค์ชั้นที่ 1"); load("heaven"); $("hud").classList.add("on"); dots(1,[]); await f(); await walk(ST.at[0]); const w=at(0);
  await askW(w,VQ,"โบนัส · ตอบได้ครั้งเดียว",300); dots(1,["done"]); close_(); await card(w,"สาธุ ความดีเล็ก ๆ ก็พาขึ้นที่สูงได้<br><span class=\"sm\">ตัวอย่างนี้ถือว่าผ่านทุกคำตอบ ในเกมจริงตอบถูกได้โบนัส +0.5</span>",["ขึ้นชั้นต่อไป"]); ST.open=true; talk=null; await later(VIEW==="off"?0:900); await walk(ST.end);
  await card("","<b>จบเส้นทางตัวอย่าง</b><br>ในเกมจริงบันไดนี้พาไปชั้นดาวดึงส์ รวมทั้งหมด 6 ชั้น",["เล่นใหม่ตั้งแต่ต้น","ไปด่านนรก"]).then(k=>k?doHell():location.reload()); }

/* ---------- ลูปภาพ ---------- */
const cp=new THREE.Vector3(), ct=new THREE.Vector3(), tp=new THREE.Vector3(), tt=new THREE.Vector3(), cq=new THREE.Vector3();
function step(dt){ TT+=dt; TIME.value=TT; const p=me.position;
  if(mode==="walk"){ const rem=goal-s, top=4.3*boost; vel=lerp(vel,Math.min(top,.7+rem*2.6),1-Math.exp(-dt*7)); s=Math.min(goal,s+vel*dt); const u=clamp(s/L,0,1), q=ST.cv.getPointAt(u), t=ST.cv.getTangentAt(u); p.x=q.x; p.z=q.z; turn(me,Math.atan2(t.x,t.z),dt*11); if(goal-s<.03&&arrive){ const a=arrive; vel=0; a(); } } else { vel=0; if(talk) turn(me,Math.atan2(talk.o.position.x-p.x,talk.o.position.z-p.z),dt*7); }
  p.y=lerp(p.y,ST.y(p.x,p.z),1-Math.exp(-dt*14)); gait(me,dt,Math.min(vel,6)); ST.tick(dt);
  key.position.set(p.x+ST.kp[0],ST.kp[1],p.z+ST.kp[2]); key.target.position.set(p.x,0,p.z-2);
  const por=C.aspect<1, climb=ST.open&&p.z<ST.GZ+3?clamp((ST.GZ+3-p.z)/3,0,1):0;
  if(mode==="title"){ const a=.35+Math.sin(TT*.25)*.25; tp.set(p.x+Math.sin(a)*-3.4,1.35,p.z-3.4); tt.set(p.x,por?.62:.95,p.z); }
  else if(talk){ const n=talk.o.position, z=talk.o.scale.x/1.35; let dx=n.x-p.x,dz=n.z-p.z; const l=Math.hypot(dx,dz)||1; dx/=l; dz/=l; const D=(por?3.5:3.1)*z+.35, sd=talk.side*(1.6*z); tp.set(n.x-dx*D-dz*sd,n.y+1.45*z,n.z-dz*D+dx*sd); tt.set(n.x-dx*.3,n.y+1.02*z,n.z-dz*.3); }
  else { let d=(me.rotation.y-yaw+Math.PI)%TAU; if(d<0) d+=TAU; yaw+=(d-Math.PI)*(1-Math.exp(-dt*2.2)); const D=lerp(por?6.2:6.6,4.2,climb), P=lerp(.36,.16,climb); tp.set(p.x-Math.sin(yaw)*Math.cos(P)*D+.5,p.y+1.2+Math.sin(P)*D,p.z-Math.cos(yaw)*Math.cos(P)*D); tt.set(p.x+Math.sin(yaw)*2,p.y+1.15,p.z+Math.cos(yaw)*2); }
  const k=snap?1:1-Math.exp(-dt*(talk?4.2:5)); cp.lerp(tp,k); ct.lerp(tt,k); snap=false; shake=Math.max(0,shake-dt*1.6); C.position.copy(cp); if(shake) C.position.add(cq.set((Math.random()-.5)*.2*shake,(Math.random()-.5)*.2*shake,0)); C.lookAt(ct);
  fill.position.copy(cp); fill.position.y+=1.5; fill.target.position.copy(ct);
  /* ยกภาพขึ้นให้หน้าผู้ถามอยู่เหนือแผ่นคำถาม */
  offT=lerp(offT,off?Math.min(off,innerHeight*.72)-60:0,1-Math.exp(-dt*7)); if(offT>1) C.setViewOffset(innerWidth,innerHeight,0,offT/2,innerWidth,innerHeight); else if(C.view) C.clearViewOffset(); }
const draw=()=>{ if(R) R.render(S,C); };
let last=0, fc=0, ft=0; function loop(t){ requestAnimationFrame(loop); if(document.hidden||window.__hold||VIEW==="off"||!ST){ last=t; return; } const raw=t-last, dt=Math.min(.05,raw/1000||.016); last=t; fc++; step(dt); if(mode==="ask"&&offT>off-70&&fc&1) return; draw();
  if(mode==="walk"&&raw<400){ ft=ft?ft*.95+raw*.05:raw; if(fc%60===0&&ft>30&&SCALE>.5){ SCALE*=.8; fit(); if(SCALE<.7) key.castShadow=false; } } }
/* ---------- ปุ่ม ---------- */
const VN={hi:"ภาพ: สวย",low:"ภาพ: เบา",off:"ปิดฉาก"}; function setView(v){ VIEW=v; LOW=v==="low"; try{ localStorage.setItem("dh4:view",v); }catch(e){} $("view").textContent=VN[v]; document.body.classList.toggle("off",v==="off"); if(v!=="off"){ SCALE=1; key.castShadow=v==="hi"; fit(); snap=true; } else if(arrive){ const a=arrive; place(goal); a(); } }
$("view").onclick=()=>setView(VIEW==="hi"?"low":VIEW==="low"?"off":"hi");
document.addEventListener("pointerdown",e=>{ if(mode==="walk"&&!e.target.closest("button")) boost=2.4; });
document.querySelectorAll("#pick button").forEach(b=>b.onclick=()=>{ document.querySelectorAll("#pick button").forEach(x=>x.classList.toggle("on",x===b)); setMe(b.dataset.g); });
$("start").onclick=()=>{ $("title").classList.add("gone"); mode="stand"; const h=Q.get("go"); (h==="hell"?doHell:h==="heaven"?doHeaven:exam)(); };
setMe("tm"); load("road"); setView(VIEW); $("load").remove(); requestAnimationFrame(loop);
window.__W={step,draw,info:()=>({mode,st:document.body.dataset.st,s:+s.toFixed(1),goal:+goal.toFixed(1),z:+me.position.z.toFixed(1),y:+me.position.y.toFixed(2),calls:R&&R.info.render.calls,tri:R&&R.info.render.triangles})};
