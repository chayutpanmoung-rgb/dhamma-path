/* ต่อฉาก 3D เข้ากับหน้าสอบเดิม · โหลดหลังสคริปต์หลัก แล้วครอบฟังก์ชันเดิม ไม่แก้กติกาคะแนน
   สอบ: เดินถึงผู้ถาม → หน้าสอบเดิมวาดคำถามในแผ่นด้านล่าง · นรก: เลือกตอบ 3 ข้อ ถูก 2 (ตรวจที่เซิร์ฟเวอร์) · สวรรค์: ข้อเขียนเหมือนเดิม
   เปิดฉากไม่ได้ เครื่องช้า หรือกดปิดฉาก = กลับไปหน้าถาม-ตอบเดิม ข้อสอบเดินต่อ */
(function(){
const BASE=(document.currentScript&&document.currentScript.src||location.href).replace(/[^/]*$/,"").replace(/live\/$/,"");
const css=document.createElement("style"); css.textContent=`
body.d3tb.d3on>#d3c+div{position:fixed!important;left:0;right:0;opacity:.96}#d3c{position:fixed;inset:0;width:100%;height:100%;z-index:0;display:none;background:#dfe9ee}
#d3v{position:fixed;right:10px;top:calc(8px + env(safe-area-inset-top));z-index:12;display:none;font:inherit;font-size:.85rem;font-weight:600;min-height:40px;padding:0 14px;border:0;border-radius:12px;background:rgba(255,250,240,.92);color:var(--teak);box-shadow:0 1px 6px rgba(0,0,0,.18)}
#d3n{position:fixed;left:10px;top:calc(8px + env(safe-area-inset-top));z-index:11;display:none;max-width:62vw;padding:6px 14px 8px;border-radius:12px;background:rgba(255,250,240,.92);color:var(--teak);box-shadow:0 1px 6px rgba(0,0,0,.18);line-height:1.35}#d3n b{display:block;font-size:.98rem}#d3n span{font-size:.8rem;color:var(--mute)}
#d3n .dt{display:flex;gap:4px;margin-top:4px}#d3n .dt i{flex:1;max-width:26px;height:6px;border-radius:3px;background:#dccdab}#d3n .dt i.ok{background:var(--green)}#d3n .dt i.no{background:var(--red)}
#d3t{position:fixed;left:50%;bottom:calc(24px + env(safe-area-inset-bottom));transform:translateX(-50%);z-index:4;padding:7px 16px;border-radius:12px;background:rgba(42,24,14,.78);color:#fff3dc;font-size:.92rem;opacity:0;transition:opacity .3s;pointer-events:none;white-space:nowrap}
#d3f{position:fixed;inset:0;z-index:13;display:grid;place-items:center;text-align:center;padding:24px;font-size:1.7rem;font-weight:700;line-height:1.4;opacity:0;pointer-events:none;transition:opacity .45s;background:#1c0a06;color:#ffe2b0}#d3f small{display:block;font-size:.95rem;font-weight:400;opacity:.85;margin-top:6px}#d3f.sky{background:#fff6e4;color:#7a4210}#d3f.on{opacity:1;pointer-events:auto}
#d3l{opacity:0;transition:opacity .35s .15s;margin-top:22px;font-size:1rem;font-weight:400}#d3l.on{opacity:1}#d3l svg{display:block;width:min(74vw,300px);height:auto;margin:0 auto;overflow:visible}
#d3l .bar{width:min(62vw,240px);height:5px;border-radius:9px;margin:14px auto 8px;background:rgba(255,226,176,.2);overflow:hidden}#d3l .bar i{display:block;height:100%;width:100%;border-radius:9px;transform-origin:0 50%;transform:scaleX(0);background:#ffb45c}#d3l .lpc{font-weight:700;font-variant-numeric:tabular-nums}#d3f.sky #d3l .bar{background:rgba(122,66,16,.16)}#d3f.sky #d3l .bar i{background:#e08a2c}
body.d3on{overflow:hidden}body.d3on #d3c,body.d3on #d3n{display:block}body.d3v #d3v{display:block}body.d3on header,body.d3on .lineban{display:none}body.d3v:not(.d3on) header .row{padding-right:104px}
body.d3on main{position:fixed;left:0;right:0;bottom:0;margin:0 auto;max-width:620px;padding:0;z-index:3;transition:transform .28s,visibility .28s}
body.d3on.d3walk main{transform:translateY(106%);visibility:hidden}body.d3on.d3walk #d3t{opacity:1}
body.d3on #app{max-height:70vh;overflow:auto;overscroll-behavior:contain;border-radius:20px 20px 0 0;background:var(--paper);box-shadow:0 -4px 24px rgba(0,0,0,.25);padding-bottom:env(safe-area-inset-bottom)}
body.d3on #app .card{border:0;border-radius:0;margin:0;box-shadow:none;padding:12px 16px 14px;background:transparent}body.d3on #app>.btn{margin:0 16px 14px}
body.d3on #app .npc .av,body.d3on #app .guard,body.d3on #app .realm-hell,body.d3on #app .realm-sky,body.d3on #app .bar{display:none}body.d3on #app .npc{margin:4px 0}body.d3on #app .npc .say{max-width:none;flex:1}
body.d3on #app .opt{margin:6px 0;padding:9px 12px;line-height:1.45}body.d3on #app .chgrid .opt{margin:0}body.d3on #app .qtext{margin:4px 0 8px}body.d3on #app .npc .say{font-size:.84rem;padding:6px 10px;line-height:1.45}body.d3on.d3ex #app .qhead{display:none}body.d3on #app #chok[disabled],body.d3on #app #hOk[disabled]{opacity:1;background:#b9a68f}body.d3on .qbadge{bottom:auto;top:calc(56px + env(safe-area-inset-top))}body.d3tb.d3on .qbadge{top:calc(86px + env(safe-area-inset-top))}
@media (max-height:700px) and (orientation:portrait){body.d3on #app{max-height:76vh}body.d3on #app .npc .say{white-space:nowrap;overflow:hidden;text-overflow:ellipsis;padding:4px 10px}body.d3on #app .npc .say b{display:inline;margin-right:6px}body.d3on #app .qtext{font-size:1rem}body.d3on #app .opt{padding:6px 10px;margin:5px 0;font-size:.95rem}}
body.d3v .toast{bottom:auto;top:calc(72px + env(safe-area-inset-top));z-index:14}
body.d3tb #d3v,body.d3tb #d3n{top:calc(38px + env(safe-area-inset-top))}body.d3tb.d3v .toast{top:calc(102px + env(safe-area-inset-top))}
body.d3on #app .ppad{padding:12px}body.d3on #app .chgrid .opt{padding:10px}
body.d3on #peek{top:calc(64px + env(safe-area-inset-top))}
.d3w{font-weight:700;color:var(--red)}body.d3on .d3w.sky{color:#b5560f}
body.d3ws #app>.card,body.d3ws #app>.btn{display:none}body.d3ws #app>.d3sec{display:block}body.d3ws #app>.card h2{font-size:1.02rem}body.d3ws .wsfig img{max-height:112px;width:auto;max-width:100%}body.d3ws .wsit .wsfig img{max-height:none;width:100%;max-width:420px}
#d3nav{position:sticky;bottom:0;display:none;gap:8px;padding:8px 16px calc(10px + env(safe-area-inset-bottom));background:linear-gradient(rgba(255,253,247,0),var(--paper) 22%);z-index:3}body.d3ws #d3nav{display:flex}#d3nav .btn{margin:0;flex:1}#d3nav .btn.ghost{flex:0 0 auto;background:var(--paper)}
body.d3dr #app{max-height:58vh}body.d3dr #app .pcg .pc svg{height:64px;width:auto;margin:0 auto}
@media (min-width:900px) and (orientation:landscape){body.d3on main{left:auto;right:18px;margin:0;width:460px;bottom:0}body.d3on #app{max-height:86vh}}
@media (prefers-reduced-motion:reduce){body.d3on main,#d3f{transition:none}}`; document.head.appendChild(css);
document.body.insertAdjacentHTML("afterbegin",`<canvas id="d3c"></canvas>`); document.body.insertAdjacentHTML("beforeend",`<div id="d3n"></div><button id="d3v" type="button"></button><div id="d3t">แตะจอเพื่อเดินเร็วขึ้น</div><div id="d3f"></div>`);
const B=document.body.classList, VN={hi:"ภาพ: สวย",low:"ภาพ: เบา",off:"ภาพ: ปิดฉาก"}, el=id=>document.getElementById(id);
if(typeof IS_TEST!=='undefined'&&IS_TEST) B.add('d3tb');
let cur=null, ready=false;   // cur = {k:'exam'|'under'|'over', id}
const on3=()=>ready&&window.D3&&D3.ok();
const vlab=()=>{ el("d3v").textContent=window.D3&&!D3.can()?"เครื่องนี้ไม่มี 3D":VN[window.D3?D3.view():"off"]; };
const show=()=>{ B.add("d3on"); B.remove("d3walk"); }, hide=()=>{ B.add("d3on","d3walk"); };
function exit3(keepBtn){ B.remove("d3on","d3walk","d3ex","d3ws","d3dr"); if(!keepBtn) B.remove("d3v"); el("d3f").classList.remove("on"); if(cur&&cur.off) cur.off(); if(cur&&window.D3) D3.close(); cur=null; }
const nameBar=(t,s,d)=>{ el("d3n").innerHTML=`<b>${esc(t)}</b><span>${esc(s||"")}</span>${d?`<div class="dt">${d.map(x=>`<i class="${x===true?"ok":x===false?"no":""}"></i>`).join("")}</div>`:""}`; };
async function fade(t,s,sky){ const f=el("d3f"); f.className=sky?"sky":""; f.innerHTML=`<div>${esc(t)}<small>${esc(s||"")}</small></div>`; void f.offsetWidth; f.classList.add("on"); await sleep(480); }
/* ---------- หน้ารอโหลด: ดอกบัวบานตามที่โหลดได้จริง ---------- */
const PT="M0 0C-19 -13 -25 -48 0 -86C25 -48 19 -13 0 0Z", LOT=[ /* [มุมตอนบาน, สูง, กว้าง, ชั้น 0 หลัง 1 กลาง 2 หน้า] เรียงจากหลังมาหน้า */
 [-46,1.06,1,0],[46,1.06,1,0],[-24,1.16,1,0],[24,1.16,1,0],[0,1.2,1,0],[-68,1,1,1],[68,1,1,1],[-38,.98,1.06,1],[38,.98,1.06,1],[-13,1,1.06,1],[13,1,1.06,1],[-86,.86,1,2],[86,.86,1,2],[-56,.76,1.1,2],[56,.76,1.1,2],[-27,.7,1.15,2],[27,.7,1.15,2],[0,.66,1.2,2]];
const lotusSvg=()=>`<svg viewBox="0 0 280 190" role="img" aria-label="ดอกบัวกำลังบาน"><defs>${[["a","#ffeaf0","#f08fb0","#d9628e"],["b","#fff3f5","#f7a9c2","#e27a9f"],["c","#fffafa","#fbc6d6","#ec92b2"]].map(g=>`<linearGradient id="lt${g[0]}" x1="0" y1="1" x2="0" y2="0"><stop offset="0" stop-color="${g[1]}"/><stop offset=".62" stop-color="${g[2]}"/><stop offset="1" stop-color="${g[3]}"/></linearGradient>`).join("")}<radialGradient id="ltg"><stop offset="0" stop-color="#ffd98a" stop-opacity=".85"/><stop offset=".5" stop-color="#ffcf7a" stop-opacity=".28"/><stop offset="1" stop-color="#ffcf7a" stop-opacity="0"/></radialGradient></defs>
<circle id="ltG" cx="140" cy="96" r="112" fill="url(#ltg)"/><g fill="none" stroke="#7fb3a6" stroke-width="1.6">${[[118,11,.32],[88,7.5,.5],[56,4.5,.7]].map(e=>`<ellipse cx="140" cy="160" rx="${e[0]}" ry="${e[1]}" opacity="${e[2]}"/>`).join("")}</g>
<g fill="#5f9a62" stroke="#3f7748" stroke-width="1"><path d="M140 158C104 146 62 148 40 160C70 170 112 170 140 158Z"/><path d="M140 158C176 146 218 148 240 160C210 170 168 170 140 158Z"/></g>
${LOT.map((p,i)=>`<path class="lp" d="${PT}" fill="url(#lt${"abc"[p[3]]})" stroke="#cf6a92" stroke-opacity=".45" stroke-width=".9" data-i="${i}"/>`).join("")}<g fill="#6fa862" stroke="#3f7748" stroke-width=".8"><path class="ls" d="M0 0C-9 -8 -11 -26 0 -40C11 -26 9 -8 0 0Z"/><path class="ls" d="M0 0C-9 -8 -11 -26 0 -40C11 -26 9 -8 0 0Z"/></g></svg>`;
const ez=t=>{ t=Math.max(0,Math.min(1,t)); return t*t*(3-2*t); };
function lotusAt(v){ const g=el("d3l"); if(!g) return; g.querySelectorAll(".lp").forEach((e,i)=>{ const [a,hh,w,z]=LOT[i], o=ez((v-[.42,.2,0][z])/[.58,.62,.55][z]), b=.13+.87*o, B0=1.12-.0052*Math.abs(a); e.setAttribute("transform",`translate(140 158) rotate(${(a*b).toFixed(2)}) scale(${(w*(.62+.38*o)).toFixed(3)} ${((B0+(hh-B0)*o)*(.84+.16*ez(v*1.4))*1.25).toFixed(3)})`); });
  g.querySelectorAll(".ls").forEach((e,i)=>e.setAttribute("transform",`translate(140 160) rotate(${(i?1:-1)*(16+80*ez(v/.5))}) scale(1.1 ${1.25-.35*ez(v/.5)})`)); const G=el("ltG"); G.setAttribute("opacity",(.12+.88*v).toFixed(3)); G.setAttribute("r",(60+62*v).toFixed(1)); g.querySelector(".bar i").style.transform=`scaleX(${v.toFixed(4)})`; g.querySelector(".lpc").textContent=Math.round(v*100)+"%"; }
let LV=null;
/* เปิดม่านพร้อมดอกบัว: เรียกก่อนโหลดตัวละครและฉาก */
async function loadOn(t,s,sky){ D3.loadBegin(); await fade(t,s,sky); const f=el("d3f"); if(!f.classList.contains("on")) return; f.firstElementChild.insertAdjacentHTML("beforeend",`<div id="d3l">${lotusSvg()}<div class="bar"><i></i></div><span class="lpc">0%</span><small>ครั้งแรกรอสักครู่ ครั้งต่อไปจะเร็วขึ้น</small></div>`); void f.offsetWidth; const my=LV={v:0,end:false}; lotusAt(0); el("d3l").classList.add("on"); let last=performance.now();
  const step=n=>{ if(LV!==my||!el("d3l")||!el("d3f").classList.contains("on")) return; const dt=Math.min(.1,(n-last)/1000); last=n; const p=my.end?1:Math.min(.96,D3.loadState().p*.96), d=p-my.v; if(d>.0005){ my.v=Math.min(p,my.v+Math.max(.05,d*(my.end?9:4))*dt); lotusAt(my.v); } if(my.end&&my.v>.999) return my.done&&my.done(); requestAnimationFrame(step); }; requestAnimationFrame(step); }
/* โหลดเสร็จ: บานเต็มดอกแล้วค่อยเปิดฉาก */
async function loadOff(ok,ms){ const my=LV; if(ok&&my&&el("d3l")){ await Promise.race([new Promise(z=>{ my.done=z; my.end=true; }),sleep(900)]); await sleep(260); } LV=null; if(ok) await unfade(ms||0); else el("d3f").classList.remove("on"); }
const unfade=async ms=>{ await sleep(ms||0); el("d3f").classList.remove("on"); };
function boot(){ if(ready||!window.D3) return; ready=D3.init({canvas:el("d3c"),base:BASE,onview:(v,m)=>{ /* ฉากเปิดไม่ได้: กลับหน้าเดิมทันที */ B.remove("d3on","d3walk","d3ws","d3dr"); el("d3f").classList.remove("on"); vlab(); scrollTo(0,0); if(m) toast(m+" ใช้หน้าถาม-ตอบแทน",4500); },onwalk:w=>{ if(cur) w?hide():0; }})||true; vlab();
  el("d3v").onclick=()=>{ if(!D3.can()) return toast("เบราว์เซอร์นี้เปิดภาพ 3D ไม่ได้ สอบแบบถาม-ตอบได้ตามปกติ หรือลองเปิดด้วย Chrome / Safari",5000); const o={hi:"low",low:"off",off:"hi"}, v=o[D3.view()]; D3.setView(v); vlab(); if(v==="off"){ B.remove("d3on","d3walk","d3ws","d3dr"); el("d3f").classList.remove("on"); } else if(cur&&cur.open){ B.add("d3on"); if(cur.k==="ws"){ B.add("d3ws"); cur.show(cur.step); } if(cur.k==="dress") B.add("d3dr"); } else toast("ฉากจะขึ้นตั้งแต่ข้อถัดไป"); };
  const sz=()=>D3.sheet(B.contains("d3on")&&!B.contains("d3walk")&&!(innerWidth>=900&&innerWidth>innerHeight)?el("app").offsetHeight:0,B.contains("d3tb")?96:66); new ResizeObserver(sz).observe(el("app")); new MutationObserver(sz).observe(document.body,{attributes:true,attributeFilter:["class"]});
  if(window.visualViewport){ const v=visualViewport, f=()=>{ const k=Math.max(0,innerHeight-v.height-v.offsetTop), m=document.querySelector("main"); if(!B.contains("d3on")||k<80){ m.style.bottom=""; el("app").style.maxHeight=""; return; } m.style.bottom=k+"px"; el("app").style.maxHeight=v.height*.94+"px"; }; v.addEventListener("resize",f); v.addEventListener("scroll",f); } }
/* หน้าทดสอบเท่านั้น: ?xp=800 ดูแสงของระดับนั้น (แค่ภาพ ไม่บันทึก) */
const XV=typeof IS_TEST!=="undefined"&&IS_TEST?Number(new URLSearchParams(location.search).get("xp"))||0:0;
const look=()=>{ const e=enl(XV||PL.xp||0); return {g:P.g||"m",skin:P.skin||null,glasses:!!P.glasses,face:P.face||0,lv:e.lv,st:e.i,aura:e.aura}; };
/* เลเวลขึ้นตั้งแต่ครั้งก่อนที่เข้าฉาก: แสงวาบรอบตัวตอนเปิดฉาก (จำในเครื่องต่อคน) */
function lvUp(){ try{ const e=enl(PL.xp||0), k="dh5:lv:"+ME.key, o=lget(k,null); lset(k,e.lv); if(o!=null&&e.lv>o){ D3.burst(); const s=STAGES_ENL.reduce((a,x,i)=>(o-1)*LV_XP+LV_XP-1>=x.xp?i:a,0); toast(e.i>s?`เลื่อนขั้นเป็น ${e.t} · Lv.${e.lv}`:`เลเวลขึ้นเป็น Lv.${e.lv}`,2600); return true; } }catch(_){ } return false; }
/* เลเวลขึ้นขณะอยู่ในฉาก (เช่น เพิ่งส่งใบงาน): รอปิดกล่องข้อความก่อนแล้วค่อยแสดงแสง */
const o_add=addXP; addXP=function(n,why){ const b=enl(PL.xp).lv, r=o_add(n,why), a=enl(PL.xp).lv; if(a>b&&on3()&&cur&&cur.open&&ME){ const me=cur; lset("dh5:lv:"+ME.key,a); let k=0; const t=setInterval(()=>{ if(cur!==me||!on3()||++k>240) return clearInterval(t); if(k<4||el("modal").classList.contains("on")) return; clearInterval(t); D3.player(look()).then(()=>D3.burst()).catch(()=>{}); },350); } return r; };
const openShot=async()=>{ if(!on3()) return; setTimeout(()=>{ if(on3()) lvUp(); },250); await D3.intro(); };
/* ผู้ถามในฉาก จากชื่อในข้อมูลเดิม */
function who3(ch,si){ const n=((STAGE_NPC[ch]||[])[si]||{}).npc||{}; if(n.monk) return {k:/ธุดงค์|รักษาคัมภีร์/.test(n.name)?"monk":"smonk",name:n.name}; if(n.long){ const o={cloth:[n.cloth||"#c0504d",.55,3]}; if(/^#[9a-f]/i.test(n.hair||"")&&n.hair.length===4) o.hair=["#dcd8d2",.94,42]; if(/ศีล/.test(n.name)) o.cloth=["#ffffff",.9,3.6]; return {k:"woman",name:n.name,wai:1,o}; } if(n.beard) return {k:"elder",name:n.name,wai:1}; return {k:"noble",name:n.name,wai:1,o:{cloth:[n.cloth||"#7b4fa0",.6,3]}}; }

/* ---------- สอบ ---------- */
/* ---------- ภาพนิ่งของตัว 3D แทนตัวการ์ตูนแบน (หน้าหลัก ตัวฉัน เลื่อนขั้น แต่งตัว) ภาพโหลดไม่ได้ใช้ตัวเดิม ---------- */
const PFS={}, pfp=(g,o,alt,cls)=>{ const s=Math.max(0,TONES.indexOf(o.skin||TONES[1])), k=`${g}${s}${Math.min(5,Math.max(0,+o.face||0))}${o.glasses?1:0}`; PFS[k+cls]=alt; return `<span class="pf ${cls||""}"><img src="${BASE}me/${k}.webp" alt="" width="320" height="420" onerror="pfBad(this,'${k+cls}')"></span>`; };
window.pfBad=(e,k)=>{ const s=e.parentNode; if(s) s.outerHTML=PFS[k]||""; };
css.textContent+=`.pf{display:block;position:relative;border-radius:14px;overflow:hidden;background:linear-gradient(180deg,#fdf3dc,#f3dcb0);aspect-ratio:320/400}.pf img{display:block;width:100%;height:auto;position:relative}.pf.lit:before{content:"";position:absolute;left:50%;top:27%;width:118%;aspect-ratio:1;transform:translate(-50%,-50%);border-radius:50%;background:radial-gradient(closest-side,var(--au),transparent)}.pf.hd{aspect-ratio:1;border-radius:50%;width:54px;margin:0 auto 3px}.pf.hd img{width:350%;max-width:none;position:absolute;left:-131%;top:-62%}.pc .pf{width:100%;max-width:66px;margin:0 auto 4px}.pcg .pc{min-width:0}body.d3dr #app .pcg .pc .pf{width:58px}`;
const o_me=meSvg; meSvg=function(){ const r=o_me(), e=enl(PL.xp||0), a=[null,"#ffedb0","#ffdf90","#ffd074","#ffc152","#ffb52e"][e.i]; r.svg=pfp(PL.g||"m",{skin:PL.skin,face:PL.face,glasses:PL.glasses},r.svg,a?"lit":""); if(a) r.svg=r.svg.replace('class="pf lit"',`class="pf lit" style="--au:${a}"`); return r; };
const drf=o=>o&&"face" in o&&!("stage" in o)&&!("elder" in o)&&!("aura" in o);
const o_mk=monk, o_tv=traveler, o_fh=faceHead; monk=function(g,o){ const s=o_mk.apply(this,arguments); return drf(o)?pfp(g,o,s,""):s; }; traveler=function(g,o){ const s=o_tv.apply(this,arguments); return drf(o)?pfp(g,o,s,""):s; };
faceHead=function(i,gl,sk){ return pfp((draft&&draft.g)||"m",{skin:sk,face:i,glasses:gl},o_fh.apply(this,arguments),"hd"); };
const o_next=nextItem, o_finish=finishExam, o_home=renderHome, o_login=renderLogin, o_ask=askRealm, o_done=realmDone, o_send=sendRealm;
/* คนหนึ่งถาม 5 ข้อแล้วค่อยเดิน (ครูเลือก 23 ธ.ค.) · ข้อเขียนท้ายสุดรวมไว้ที่คนสุดท้าย · ลำดับข้อและการส่งคำตอบไม่เปลี่ยน */
const PER=5;
function stops(ex){ if(ex.d3s) return ex.d3s; const L=ex.items; let w=L.length; while(w>0&&L[w-1].t==="w") w--; const g=L.map((_,i)=>i<w?i/PER|0:w?((w-1)/PER|0)+1:0), n=g.length?g[g.length-1]+1:1; return ex.d3s={g,n,first:i=>i===0||g[i-1]!==g[i],k:i=>g.slice(0,i+1).filter(x=>x===g[i]).length,m:i=>g.filter(x=>x===g[i]).length}; }
/* ชื่อและคำทักทายในแผ่นคำถามให้ตรงกับคนที่ยืนอยู่ */
function sayBy(ex,i){ const q=stops(ex), L=STAGE_NPC[ex.c.id]||[], s=L.length?L[q.g[i]%L.length]:null, e=document.querySelector("#app .npc"); if(!s||!e) return; const it=ex.items[i], t=q.first(i)&&s.intro&&s.intro.length?W(s.intro.join(" ").replace(/ ?จากคัมภีร์แห่ง\S+/,"").replace(/\b4 (?=เรื่อง|ข้อ)/,q.m(i)+" ")).replace(/\{me\}/g,ME.name.split(" ")[0])+(it.t==="w"?" ข้อเขียนให้อธิบายด้วยความเข้าใจของตนเอง":""):it.t==="w"?"ข้อนี้ให้เขียนอธิบายด้วยความเข้าใจของตนเอง":W(GUIDE_SAY[i%GUIDE_SAY.length]); e.innerHTML=`<div class="av">${npcSvg(s.npc)}</div><div class="say"><b>${esc(s.npc.name)} · ${esc(s.city)}</b>${esc(t)}</div>`; }
nextItem=async function(){ boot(); const ex=EX; if(!ex) return; stopTimer(); B.add("d3v","d3ex");
  while(ex.i<ex.items.length&&doneItem(ex.items[ex.i])) ex.i++;
  const end=ex.i>=ex.items.length;
  if(on3()&&!end&&!(cur&&cur.k==="exam"&&cur.id===ex.s.sid&&cur.open)){ el("app").innerHTML=`<div class="card small"><span class="spin"></span>กำลังเปิดฉาก… ครั้งแรกโหลดราว 5–8 MB</div>`; const me=cur={k:"exam",id:ex.s.sid}; await loadOn(ex.c.title.split(" ").slice(0,2).join(" "),ex.c.title.split(" ").slice(2).join(" "),true); if(EX!==ex||cur!==me) return; await D3.player(look()).catch(()=>{}); const S5=stops(ex), nl=(STAGE_NPC[ex.c.id]||[0]).length||1, list=Array.from({length:S5.n},(_,g)=>who3(ex.c.id,g%nl)); ex.d3at=-1; const ok=await D3.exam(ex.c.id,list,S5.g[ex.i]); if(EX!==ex) return; if(cur) cur.open=ok; await loadOff(ok); if(EX!==ex) return; if(ok){ nameBar(ex.c.title.split(" ").slice(0,2).join(" "),ME.name); hide(); await openShot(); if(EX!==ex) return; } }
  if(on3()&&cur&&cur.open){ nameBar(ex.c.title.split(" ").slice(0,2).join(" ")+(ex.official?" · รอบจริง":" · รอบฝึก"),end?"ครบทุกข้อแล้ว":`ข้อ ${ex.i+1} จาก ${ex.items.length}`+(stops(ex).m(ex.i)>1?` · คนนี้ถามข้อที่ ${stops(ex).k(ex.i)}/${stops(ex).m(ex.i)}`:"")); if(end||ex.d3at!==stops(ex).g[ex.i]){ hide(); if(end) await D3.end(); else { const g=stops(ex).g[ex.i]; await D3.walkTo(g); if(on3()) ex.d3at=g; } } if(EX!==ex) return; if(on3()) show(); else B.remove("d3on","d3walk"); }
  o_next(); if(!end) sayBy(ex,ex.i); el("app").scrollTop=0; };
finishExam=async function(){ exit3(); return o_finish(); };
renderHome=function(r){ exit3(); return o_home(r); }; renderLogin=function(){ exit3(); return o_login(); };
realmDone=function(){ exit3(); return o_done(); };

/* ---------- นรก (หุบเขา) และสวรรค์ (ยอดเขา) ---------- */
const GT=["#c8402c","#4f9a6a","#c9b090","#8a78b8","#d8607f","#4f8fb8","#e0ae40","#7a6a78"];
/* ด่านสุดท้ายของแต่ละขุมเป็นบอสประจำขุม ถ้าไฟล์โหลดไม่ได้ใช้ยมทูตตัวเดิม */
const YKC=["#d42a1e","#2a2f9a","#8f9298","#7a34b8","#1c8a4a","#f0801c","#8a1a16","#4a4442"];   // สียักษ์ลูกน้องตามบอสของขุม
const BSZ=[1.2,1.2,1.24,1.2,1.24,1.22,1.26,1.36];
const uw=(lv,T)=>T?[{k:"noble",name:"ผู้ดูแลทางช่วงแรก"},{k:"woman",name:"ผู้ดูแลทางช่วงกลาง"},{k:"elder",name:VALLEY_GUARD,o:{spear:"staff",size:1.06}}]:[0,1,2].map(i=>{ const g={k:"guard",name:i<2?"ยมทูตประจำขุม":HELL_GUARD[lv-1],o:{spear:1,size:i<2?1:1.24,skin:[GT[(lv-1+(i<2?i+1:0))%8],i<2?.55:.62,2.4]}}; return i<2?{k:"yak",name:g.name,o:{size:i?1.06:1.02,skin:[YKC[lv-1],lv===8?.85:.96,lv===8?4.5:2.3]},alt:g}:{k:"boss"+lv,name:g.name,o:{size:BSZ[lv-1]},alt:g}; });
/* เทพผู้ปกครองประจำชั้นสวรรค์ ถ้าไฟล์โหลดไม่ได้ใช้เทวดาตัวเดิม */
const OCL=["#c9502c","#2f9a6a","#8a5ac0","#2f7fb8","#d0508a","#d8902c"], OSZ=[1.2,1.14,1.12,1.12,1.12,1.18], ocl=(lv,k)=>[OCL[lv-1],k,3];
const ow=lv=>[{k:"lord"+lv,name:HEAVEN_GUARD[lv-1],o:{size:OSZ[lv-1]},alt:{k:"deva",name:HEAVEN_GUARD[lv-1],wai:1,o:{halo:"#fff0b0",cloth:ocl(lv,.55)}}}];
const osd=lv=>{ const a=[{k:"devi",wai:1,fly:2,o:{halo:"#fff0b0",cloth:ocl(lv,.5)}},{k:"deva",wai:1,fly:2,o:{cloth:ocl(lv,.55)}}]; return lv===6?[...a,{k:"devi",fly:1,o:{size:.86,cloth:ocl(5,.4)}},{k:"devi",fly:1,o:{size:.86,cloth:ocl(1,.4)}}]:a; };
const lvName=(H,lv)=>{ const L=(H?HL():HV())[lv-1]||{}; return {n:L.n||"",m:L.m||""}; };
askRealm=async function(){ boot(); const rl=RL; if(!rl) return; B.add("d3v"); const H=rl.f.type==="hell";
  /* ผ่านด่านก่อนหน้าแล้ว: เดินขึ้นบันไดก่อนเปลี่ยนฉาก */
  if(cur&&cur.open&&cur.rl===rl&&(rl.f.done||cur.lv!==rl.f.at)&&on3()){ hide(); await D3.climb(); if(RL!==rl) return; }
  if(rl.f.done){ if(cur&&cur.open&&on3()) await fade(H?(TRAVq()?"ออกจากหุบเขาได้แล้ว":"พ้นจากนรก กลับสู่โลกมนุษย์"):W("ครบสวรรค์ทั้ง 6 ชั้น"),"",!H||TRAVq()); if(RL!==rl) return; await sleep(cur&&cur.open?700:0); return realmDone(); }
  const lv=rl.f.at, nm=lvName(H,lv), T=TRAVq();
  if(on3()&&!(cur&&cur.open&&cur.rl===rl&&cur.lv===lv)){ await loadOn(W(H?`ขุมที่ ${lv} · ${nm.n}`:`ชั้นที่ ${lv} · ${nm.n}`),nm.m,!H||T); if(RL!==rl) return; cur={k:H?"under":"over",rl,lv}; await D3.player(look()).catch(()=>{});
    const ok=H?await D3.under(lv,T,cur.w=uw(lv,T),T?{k:"elder",o:{spear:"staff",cloth:["#e8dcc8",.5,2.6]}}:{k:"smonk",fly:1,act:"wai"}):await D3.over(lv,T,cur.w=T?[{k:"elder",name:PEAK_GUARD,wai:1,o:{cloth:["#f4f1ea",.4,3]}}]:ow(lv),T?[{k:"woman",wai:1},{k:"noble",wai:1}]:osd(lv));
    if(RL!==rl) return; if(cur) cur.open=ok; await loadOff(ok,ok?120:0); if(RL!==rl) return; }
  return H?hellRound(rl,lv,nm,T):heavenStep(rl,lv,nm); };
async function heavenStep(rl,lv,nm){ if(on3()&&cur&&cur.open){ nameBar(W(`ชั้นที่ ${lv} · ${nm.n}`),`โบนัสสะสม +${fmt(rl.f.bonus)}`,HEAVENS.map((_,i)=>i<lv-1?true:null)); hide(); await D3.walkTo(0); if(RL!==rl) return; on3()?show():B.remove("d3on","d3walk"); }
  o_ask(); if(B.contains("d3on")){ const c=document.querySelector("#app .card:not(.realm-sky)"); if(c) c.insertAdjacentHTML("afterbegin",`<div class="d3w sky">${esc(cur.w[0].name)}</div><div class="small">ตอบถูกได้โบนัส +${HEAVEN_STEP} · ตอบได้ชั้นละครั้งเดียว</div>`); } el("app").scrollTop=0; }
const sheet=h=>{ el("app").innerHTML=`<div class="card">${h}</div>`; el("app").scrollTop=0; if(on3()&&cur&&cur.open) show(); else scrollTo(0,0); };
const tap=(h,b)=>new Promise(r=>{ sheet(h+b.map((x,i)=>`<button class="btn ${i?"ghost":"dark"} full" data-b="${i}">${esc(x)}</button>`).join("")); document.querySelectorAll("#app [data-b]").forEach(e=>e.onclick=()=>r(+e.dataset.b)); });
/* หลังบ้านรุ่นที่ยังไม่มีชุดเลือกตอบ (ต่ำกว่า v41): ใช้ข้อเขียนแบบเดิม ขุมละ 1 ข้อ */
let noMC=false;
async function hellWrite(rl,lv,nm,w){ if(on3()&&cur&&cur.open){ nameBar(W(`ขุมที่ ${lv} · ${nm.n}`),"ตอบผ่าน 1 ข้อ ขึ้นขุมถัดไป"); hide(); await D3.walkTo(2); if(RL!==rl) return; on3()?show():B.remove("d3on","d3walk"); }
  o_ask(); if(B.contains("d3on")){ const c=document.querySelector("#app .card:not(.realm-hell)"); if(c) c.insertAdjacentHTML("afterbegin",`<div class="d3w">${esc(w[2].name)}</div>`); } el("app").scrollTop=0; }
async function hellRound(rl,lv,nm,T){ const c=rl.c, G3=()=>on3()&&cur&&cur.open; const w=(cur&&cur.w)||uw(lv,T); let s; if(noMC) return hellWrite(rl,lv,nm,w);
  if(!G3()) sheet(`<div class="small"><span class="spin"></span>กำลังเตรียมคำถาม…</div>`);
  for(;;){ try{ s=await api("realmSet",ME.key,ME.token,c.id); break; }catch(e){ if(RL!==rl) return; el("d3f").classList.remove("on"); if(/ไม่มีคำสั่งนี้/.test(String(e&&e.message))){ noMC=true; return hellWrite(rl,lv,nm,w); } const k=await tap(`<h2>เปิดคำถามไม่ได้</h2><p>${esc(errMsg(e))}</p>`,["ลองอีกครั้ง","กลับหน้าหลัก (ทำต่อทีหลังได้)"]); if(RL!==rl) return; if(k) return renderHome(); } }
  if(RL!==rl) return; const res=s.a.map(a=>a.ok), dots=()=>[0,1,2].map(i=>i<res.length?res[i]:null), bar=()=>nameBar(W(`ขุมที่ ${lv} · ${nm.n}`),"ถูก 2 ใน 3 ข้อ ผ่านขึ้นไป",dots()); bar();
  if(!res.length&&!rl.told){ rl.told=1; if(G3()){ hide(); await D3.guide(); if(RL!==rl) return; } const g=W("พระมาลัย"); await tap(`<div class="d3w">${esc(g)}</div>${G3()?"":`<h2>${esc(W(`ขุมที่ ${lv} · ${nm.n}`))}</h2>`}<p style="margin:6px 0">${W(`${esc(nm.m)}<br>แต่ละขุมมี 3 ข้อ ตอบถูก 2 ข้อขึ้นไปจึงขึ้นขุมถัดไป ถ้าไม่ถึงต้องเริ่มขุมนี้ใหม่ด้วยคำถามชุดใหม่ พ้นนรกแล้วคะแนนบทนี้ปรับเป็น ${Math.round(rl.max*PASS_PCT)}/${rl.max}`)}</p>`,["ออกเดิน"]); if(RL!==rl) return; }
  let end=null; for(let i=res.length;i<3;i++){ if(G3()){ hide(); await D3.walkTo(i); if(RL!==rl) return; if(!on3()) B.remove("d3on","d3walk"); } const r=await askHell(rl,s,i,w[i].name,lv,nm,res); if(!r||RL!==rl) return; res.push(r.ok); bar(); if(!r.ok&&G3()) D3.shake(); end=r.end||end; await r.next; if(RL!==rl) return; }
  if(!end) return askRealm(); rl.f=end.fate;
  if(end.pass){ await tap(`<div class="d3w">${esc(w[2].name)}</div><p style="margin:6px 0">${W(`ตอบถูก ${end.okN} จาก 3 ข้อ ผ่านขุมนี้แล้ว ${rl.f.done?"ขึ้นบันไดกลับสู่โลกมนุษย์ได้เลย":"ขึ้นบันไดไปขุมถัดไปได้"}`)}</p>`,["ขึ้นบันได"]); if(RL!==rl) return; return askRealm(); }
  const k=await tap(`<div class="d3w">${esc(w[2].name)}</div><p style="margin:6px 0">${W(`ถูก ${end.okN} จาก 3 ข้อ ยังไม่พอ กลับไปเริ่มขุมนี้ใหม่ คราวนี้เปลี่ยนคำถามให้`)}</p>`,["เริ่มขุมนี้ใหม่","กลับหน้าหลัก (ทำต่อทีหลังได้)"]); if(RL!==rl) return; if(k) return renderHome();
  if(G3()){ hide(); await fade(W(`ขุมที่ ${lv} · ${nm.n}`),"เริ่มใหม่",T); D3.back(); await unfade(200); } return hellRound(rl,lv,nm,T); }
function askHell(rl,s,i,who,lv,nm,res){ return new Promise(done=>{ const q=s.qs[i], K=["ก","ข","ค","ง"]; let sel=-1, busy=false; const n=String(q.q).length+q.o.reduce((a,o)=>a+String(o).length,0), sec=Math.min(150,Math.max(Q_TIME,Math.round(30+n/5)));
  sheet(`<div class="qhead"><span class="d3w">${esc(who)}</span><span>ข้อ ${i+1}/3 · ถูกแล้ว ${res.filter(x=>x).length}</span></div>${on3()&&cur&&cur.open?"":`<div class="small">${esc(W(`ขุมที่ ${lv} · ${nm.n}`))}</div>`}<div class="tmr" id="tmr"><i></i></div><div class="tmrT" id="tmrT"></div><div class="qtext">${rich(q.q)}</div><div id="hops">${q.o.map((o,k)=>`<button class="opt" data-k="${k}"><span class="k">${K[k]}</span><span>${rich(o)}</span></button>`).join("")}</div><div class="err" id="hErr"></div><button class="btn dark full" id="hOk" disabled>แตะเลือกคำตอบก่อน</button><div id="hRes"></div>`);
  const bs=[...document.querySelectorAll("#hops .opt")], ok=el("hOk"); bs.forEach((b,k)=>b.onclick=()=>{ if(busy) return; sel=k; bs.forEach((x,j)=>x.classList.toggle("sel",j===k)); ok.disabled=false; ok.textContent=`ยืนยันคำตอบ ${K[k]}`; });
  const send=async k=>{ if(busy) return; busy=true; stopTimer(); bs.forEach(b=>b.disabled=true); ok.disabled=true; ok.innerHTML='<span class="spin"></span>กำลังตรวจ…'; el("hErr").textContent=""; let r; try{ r=await api("realmPick",ME.key,ME.token,rl.c.id,s.sid,i,k); }catch(e){ if(RL!==rl) return done(null); if(/^SESSION/.test(String(e&&e.message))){ toast(errMsg(e),4000); done(null); return askRealm(); } busy=false; ok.disabled=false; ok.textContent="ส่งอีกครั้ง"; ok.onclick=()=>send(k); el("hErr").textContent="ส่งไม่สำเร็จ: "+errMsg(e); return; }
    if(RL!==rl) return done(null); bs.forEach((b,j)=>{ b.classList.remove("sel"); if(j===r.right) b.classList.add("right"); else if(j===r.k) b.classList.add("wrong"); }); ok.remove();
    el("hRes").innerHTML=`<div class="ex">${r.ok?'<b class="ok">✓ ถูกต้อง</b>':r.k<0?'<b class="no">หมดเวลา</b>':'<b class="no">✗ ยังไม่ถูก</b>'}${r.e?`<div style="margin-top:4px">${rich(r.e)}</div>`:""}</div><button class="btn dark full" id="hNx">${i<2?"เดินต่อ":"ฟังผล"}</button>`; const a=el("app"); a.scrollTop=a.scrollHeight; r.next=new Promise(z=>{ el("hNx").onclick=z; }); done(r); };
  ok.onclick=()=>{ if(sel>=0) send(sel); }; startTimer(sec,()=>send(sel)); }); }
/* ---------- ใบงาน: ฟอร์มเดิมทั้งใบอยู่ครบใน #app แสดงทีละตอนตามจุดที่ยืน (ร่าง ส่ง ตีกลับ ใช้โค้ดเดิม) ---------- */
const o_ws=wsOpen, o_dress=openDress;
/* ใบ 16–21: ตอนย้ายมาหน้าเว็บนี้ สถานที่และรูปประกอบตกหล่น · รูปคืนจากเกมเดิม (ไฟล์อยู่ในหลังบ้านแล้ว) · สถานที่และผู้ถามใช้ชุดที่ครูเลือก 23 ธ.ค. 2569 */
Object.assign(WSPH,{
 w_dhammaduta:{f:"Wat_Buddhapadipa,_Buddhist_Temple_02.jpg",cap:"วัดพุทธปทีป กรุงลอนดอน (งานของพระธรรมทูต)",by:"jo.sau",lic:"CC BY 2.0"},
 w_waikhru:{f:"วันไหว้ครู_2558.jpg",cap:"พิธีไหว้ครู ศิษย์แสดงความเคารพต่อทิศเบื้องขวา",by:"Pitpisit",lic:"CC BY-SA 4.0"},
 w_salak:{f:"Wat_Khung_Taphao_salakabhatta_2009_1.jpg",cap:"ประเพณีสลากภัต วัดคุ้งตะเภา อุตรดิตถ์",by:"Tevaprapas",lic:"CC BY 3.0"},
 w_ubasok:{f:"Ubasok_&_Ubasika_in_Wat_Kungtaphao.jpg",cap:"อุบาสก อุบาสิการ่วมงานบุญ วัดคุ้งตะเภา อุตรดิตถ์",by:"Tevaprapas",lic:"CC BY 3.0"},
 w_homemonk:{f:"ThaiMonkOffering.jpg",cap:"นิมนต์พระมาที่บ้าน เจ้าบ้านรับรองด้วยไมตรี",by:"Rlevse",lic:"Public domain"},
 w_wai:{f:"Thailand_buddhist_nun.jpg",cap:"ประนมมือไหว้ ผู้ถือศีลในชุดขาว อุตรดิตถ์",by:"Tevaprapas",lic:"CC BY 3.0"},
 w_offer:{f:"",cap:"สิ่งของถวายพระ (อามิส)",by:"Tevaprapas",lic:"CC BY 3.0"},
 w_cook:{f:"Lady_cook.JPG",cap:"ชาวบ้านช่วยกันทำอาหารงานบุญ วัดคุ้งตะเภา",by:"Tevaprapas",lic:"Public domain"},
 w_khanda:{f:"A_symbol_in_sikh_religion_Khanda.jpg",cap:"ภาพ ก",by:"Buntytoronto",lic:"CC0"},
 w_baptism:{f:"Baptism_in_a_Catholic_Church_DSC02749.JPG",cap:"ภาพ ข",by:"NancyHeise",lic:"Public domain"},
 w_brahmin:{f:"Thai_Royal_Ploughing_Ceremony_2009_-_Phraya_Raek_Na_&_Brahmins.jpg",cap:"ภาพ ค",by:"Xiengyod",lic:"CC BY-SA 3.0"},
 w_quranold:{f:"1190_Quran_from_Uppsala_University_Library_76_r.jpg",cap:"ภาพ ง",by:"Uppsala University Library",lic:"Public domain"},
 w_shoes:{f:"Shoes_outside_a_Mosque.jpg",cap:"ถอดรองเท้าก่อนเข้ามัสยิด",by:"Emloren",lic:"CC BY-SA 4.0"},
 w_gurhall:{f:"Gurdwara_Sri_Guru_Singh_Sabha_Bangkok_(2019)_-_img_02.jpg",cap:"ห้องโถงในคุรุดวารา ผู้เข้าชมคลุมศีรษะ",by:"Chainwit.",lic:"CC BY-SA 4.0"},
 w_quran:{f:"Quran_Manuscript_1697.jpg",cap:"คัมภีร์อัลกุรอานฉบับคัดลายมือ",by:"Fred Cherrygarden",lic:"CC BY-SA 4.0"},
 w_pattani:{f:"Pattani_Central_Mosque.jpg",cap:"มัสยิดกลางจังหวัดปัตตานี",by:"Poakpong",lic:"CC BY 2.0"},
 w_assump:{f:"Assumption_Cathedral_Bangkok_2023-10_อาสนวิหารอัสสัมชัญ.jpg",cap:"อาสนวิหารอัสสัมชัญ กรุงเทพฯ",by:"Chainwit.",lic:"CC BY-SA 4.0"},
 w_gurdwara:{f:"Gurudwara_Siri_Guru_Singh_Sabha.JPG",cap:"คุรุดวาราศรีคุรุสิงห์สภา กรุงเทพฯ",by:"Melanochromis",lic:"Public domain"},
 w_devasthan:{f:"เทวสถาน_(โบสถ์พราหมณ์)_เขตพระนคร_กรุงเทพมหานคร.jpg",cap:"เทวสถานโบสถ์พราหมณ์ กรุงเทพฯ",by:"กสิณธร ราชโอรส",lic:"CC BY-SA 4.0"}
});
const NP={w16:["w_dhammaduta","w_waikhru","w_salak","w_ubasok"],w17:["w_homemonk","w_wai","w_offer","w_cook"],w18:[["w_khanda","w_baptism","w_brahmin","w_quranold"]],w19:[0,"w_shoes","w_gurhall"],w20:["w_pattani",0,"w_quran","w_assump"],w21:["w_gurdwara",0,"w_devasthan"]};
const NS={w16:["วัดประจำชุมชน","เจ้าอาวาส","#8a4a1e","ข่าวบนกระดานหน้าวัดบอกว่าพระทำอะไรให้ชุมชนบ้าง ลองเดินดูให้ครบ แล้ววางแผนว่าเดือนนี้เธอจะช่วยวัดและชุมชนอย่างไร",["กระดานข่าวชุมชน","ลานทิศ 6","ลานงานบวช","ศาลาอุบาสกวัยรุ่น"]],
 w17:["ศาลาการเปรียญ","ไวยาวัจกร","#7a5a2a","วันนี้บ้านต้นข้าวทำบุญ ช่วยลุงดูหน่อยว่าตรงไหนยังไม่เรียบร้อย แล้วไปเจอกันที่ศาลาการเปรียญ",["บ้านต้นข้าววันทำบุญ","ท่ารถสองแถว","ชานเรือนรับแขก","ลานจิตอาสา"]],
 w18:["พิพิธภัณฑ์ศาสนา","ภัณฑารักษ์","#3e5a7a","ของทุกชิ้นในพิพิธภัณฑ์เล่าเรื่องของศาสนาได้ ลองดูหลักฐานให้ดีก่อน แล้วค่อยตัดสินว่าอะไรเรียกว่าศาสนา",["ห้องภาพหลักฐาน","มุมแฟนคลับ","ริมน้ำหลังน้ำท่วม","มุมเรื่องของฉัน"]],
 w19:["โรงอาหารโรงเรียน","หัวหน้าห้อง","#3f6fae","ห้องเรามีเพื่อนหลายศาสนา งานเลี้ยงครั้งก่อนมีคนไม่สบายใจ ช่วยกันคิดหน่อยว่าครั้งหน้าจัดอย่างไรให้ทุกคนมาร่วมได้",["หน้าห้องเรียน","โต๊ะงานเลี้ยงส่งท้าย","ทางแยกเหมาะหรือไม่","ลานกิจกรรมร่วมมือ"]],
 w20:["ศาลาชุมชน","ผู้นำชุมชน","#2f5a4a","ถนนเส้นนี้มีทั้งมัสยิดและโบสถ์คริสต์ คนแถวนี้อยู่ด้วยกันมานาน เดินดูแล้วลองบอกว่าแต่ละศาสนาสอนเรื่องการให้ไว้อย่างไร",["หน้ามัสยิด","ลานแบ่งปัน","ห้องเรียน ม.4/2","หน้าโบสถ์คริสต์"]],
 w21:["ลานสมานฉันท์","หัวหน้าห้องรุ่นพี่","#8a4a6a","เพื่อนต่างศาสนาอยู่ใกล้ตัวเรากว่าที่คิด ลองดูว่าสิ่งที่เราพูดหรือโพสต์ทำให้ใครลำบากใจไหม แล้วคิดกิจกรรมให้ได้รู้จักกันมากขึ้น",["หน้าคุรุดวารา","กำแพงโพสต์","ซุ้มรู้จักเพื่อน","กระจกมองตน"]]};
for(const k in NS){ const [place,npc,bg,say,n]=NS[k]; if(!WSSTAGE[k]) WSSTAGE[k]={place,npc,bg,say}; if(!WSDECO[k]) WSDECO[k]=n.map((x,i)=>{ const p=NP[k][i]; return Array.isArray(p)?{n:x,qpic:p}:p?{n:x,pic:p}:{n:x}; }); }
/* รูปประจำข้อ (ใบ 18 ตอนที่ 1 ต้องดูภาพถึงจะตอบได้) */
const o_ws1=async id=>{ await o_ws(id); let n=0; (WSDECO[id]||[]).forEach((d,i)=>(d.qpic||[]).forEach((k,j)=>{ const q=document.querySelector(`#wsit_${i}_${j} .qtext`); if(q&&!q.parentNode.querySelector(".wsfig")){ q.insertAdjacentHTML("afterend",wsPhoto(k)); n++; } })); if(n) wsImgFill(); };
const stg0=id=>(WSSTAGE[id]||{}).place||"จุดส่งงาน";
wsOpen=async function(id){ boot(); const w=WORKSHEETS.find(x=>x.id===id); if(!on3()||!D3.hasWs(id)){ exit3(); await o_ws1(id); if(window.D3&&D3.hasWs(id)) B.add("d3v"); return; }
  const same=cur&&cur.k==="ws"&&cur.id===id&&cur.open, N=w.sec.length, endN=D3.wsEnd(id)||stg0(id), stg=WSSTAGE[id]||{npc:"พระอาจารย์",place:""}, dc=WSDECO[id]||[]; B.add("d3v"); 
  if(!same){ exit3(true); B.add("d3v"); el("app").innerHTML=`<div class="card small"><span class="spin"></span>กำลังเปิดฉาก… ครั้งแรกโหลดราว 5 MB</div>`; }
  const me=cur=same?cur:{k:"ws",id,at:-1,step:0}; if(!same){ await loadOn(`ใบงานที่ ${w.no}`,w.title,true); if(cur!==me) return; await D3.player(look()).catch(()=>{}); me.open=await D3.ws(id,w.sec.map((_,i)=>({k:"smonk",name:stg.npc,place:(dc[i]||{}).n||""}))); if(cur!==me) return; await loadOff(me.open); if(cur!==me) return; }
  await o_ws1(id); if(cur!==me) return; if(!me.open||!on3()){ B.remove("d3on","d3walk","d3ws"); return; }
  const cards=[...document.querySelectorAll("#app>.card")], intro=cards[0], secs=cards.slice(1,1+N), tail=cards.slice(1+N), home=document.querySelector("#app>.btn"); 
  const miss=i=>{ const a=wsCollect(w); return w.sec[i].items.filter((it,j)=>it.f.some(f=>!(a[i+"_"+j]||{})[f.k])).length; };
  el("app").insertAdjacentHTML("beforeend",`<div id="d3nav"><button class="btn ghost" id="d3bk"></button><button class="btn dark" id="d3nx"></button></div>`);
  const ro=!el("wsSend");
  me.show=st=>{ me.step=st; [...cards,home].forEach(e=>e&&e.classList.remove("d3sec")); const S=st===0?[intro]:st<=N?[secs[st-1]]:tail; S.forEach(e=>e.classList.add("d3sec")); if((st===0||st>N)&&home) home.classList.add("d3sec");
    const place=st===0?stg.place:st<=N?((dc[st-1]||{}).n||`จุดที่ ${st}`):endN; nameBar(place,`ใบงานที่ ${w.no} · `+(st===0?"เริ่มที่นี่":st<=N?`ตอนที่ ${st} จาก ${N}`:"ตรวจแล้วส่ง"),w.sec.map((_,i)=>miss(i)===0?true:null));
    const bk=el("d3bk"), nx=el("d3nx"); bk.style.display=st===0?"none":""; bk.textContent="ย้อน"; nx.style.display=st>N?"none":""; nx.textContent=st===0?(ro?"เดินดูคำตอบ":"เริ่มตอนที่ 1"):st<N?`เดินไปตอนที่ ${st+1}`:ro&&!tail.length?"กลับหน้าหลัก":"เดินไปส่งที่"+endN; if(st>N&&!tail.length&&home) home.classList.add("d3sec"); { let q=el("d3sum"); if(q) q.remove(); if(st>N&&!ro&&tail.length) tail[tail.length-1].insertAdjacentHTML("afterbegin",`<div id="d3sum" style="margin-bottom:8px"><div class="d3w sky">${esc(stg.npc)}</div>${w.sec.map((_,i)=>{ const m=miss(i); return `<div class="small"><a href="#wsit_${i}_0">ตอนที่ ${i+1}</a> ${m?`<b class="no">ยังว่าง ${m} ข้อ</b>`:`<b class="ok">ครบแล้ว</b>`}</div>`; }).join("")}</div>`); }
    el("app").scrollTop=0; show(); B.add("d3ws"); };
  me.go=async st=>{ if(!ro) lset(wsDraftKey(id),WSANS=wsCollect(w)); if(st>N&&ro&&!tail.length) return renderHome(); const t=st>N?N:Math.max(0,st-1); if(t!==me.at&&on3()){ if(document.activeElement) document.activeElement.blur(); hide(); if(t===N) await D3.end(); else await D3.jump(t); if(cur!==me) return; me.at=t; } if(!on3()) return; me.show(st); };
  el("d3nx").onclick=()=>{ const st=me.step; if(st>0&&st<=N&&!ro&&miss(st-1)) toast(`ตอนที่ ${st} ยังว่าง ${miss(st-1)} ข้อ กลับมาเขียนต่อได้`,2600); me.go(st+1); }; el("d3bk").onclick=()=>me.go(me.step-1);
  /* ลิงก์ "ข้อที่ควรปรับ" พาเดินไปตอนนั้น */
  if(me.off) me.off();
  const lk=async e=>{ const a=e.target.closest&&e.target.closest('a[href^="#wsit_"]'); if(!a||cur!==me||!B.contains("d3ws")) return; e.preventDefault(); const h=a.getAttribute("href").slice(1), i=+h.split("_")[1]; await me.go(i+1); const q=el(h); if(q) q.scrollIntoView({block:"start"}); }; el("app").addEventListener("click",lk); me.off=()=>el("app").removeEventListener("click",lk);
  if(same) me.show(0); else { nameBar(`ใบงานที่ ${w.no}`,w.title); B.add("d3on","d3walk"); await openShot(); if(cur!==me) return; await me.go(0); } };
/* ---------- แต่งตัว: เห็นตัวละคร 3D หน้าตรงระหว่างเลือก ---------- */
openDress=async function(first){ boot(); exit3(true); o_dress(first); if(!on3()) return; B.add("d3v"); const me=cur={k:"dress"}; const d=()=>({g:draft.g||"m",skin:draft.skin,glasses:draft.glasses,face:draft.face,lv:enl(PL.xp||0).lv,st:enl(PL.xp||0).i,aura:enl(PL.xp||0).aura}); await loadOn("แต่งตัวละคร","",true); if(cur!==me) return; await D3.player(d()).catch(()=>{}); me.open=await D3.dress(); if(cur!==me) return; await loadOff(me.open); if(cur!==me||!me.open) return; nameBar("แต่งตัวละคร","แตะเลือกแล้วดูตัวจริงได้เลย"); B.add("d3on","d3dr"); const f=()=>setTimeout(()=>{ if(cur===me) D3.player(d()); },0); el("app").addEventListener("click",f); me.off=()=>el("app").removeEventListener("click",f); };
if(window.D3) boot(); else { const t=setInterval(()=>{ if(window.D3){ clearInterval(t); boot(); } },200); setTimeout(()=>clearInterval(t),30000); }
})();
