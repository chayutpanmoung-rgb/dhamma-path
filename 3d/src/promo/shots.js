// ช็อตทั้งหมด: open = เปิดฉาก, z = จุดยืนผู้เล่น, k = ตัวละครที่กล้องจับ
const HG=lv=>[{k:"yak",o:{size:1.02}},{k:"yak",o:{size:1.02}},{k:"boss"+lv,o:{size:[1.2,1.2,1.24,1.2,1.24,1.22,1.26,1.36][lv-1]}}];
const YKC=["#d42a1e","#2a2f9a","#8f9298","#7a34b8","#1c8a4a","#f0801c","#8a1a16","#4a4442"];
const hell=lv=>D3.under(lv,false,HG(lv).map((n,i)=>i<2?{...n,o:{...n.o,skin:[YKC[lv-1],lv===8?.85:.96,lv===8?4.5:2.3]}}:n),{k:"smonk",fly:1,act:"wai"});
const OCL=["#c9502c","#2f9a6a","#8a5ac0","#2f7fb8","#d0508a","#d8902c"];
const sky=lv=>{const c=k=>[OCL[lv-1],k,3],a=[{k:"devi",wai:1,fly:2,o:{halo:"#fff0b0",cloth:c(.5)}},{k:"deva",wai:1,fly:2,o:{cloth:c(.55)}}]; if(lv===6) a.push({k:"devi",fly:1,o:{size:.86}},{k:"devi",fly:1,o:{size:.86}}); return D3.over(lv,false,[{k:"lord"+lv,o:{size:[1.2,1.14,1.12,1.12,1.12,1.18][lv-1]}}],a);};
const EL=[{k:"elder",wai:1},{k:"smonk"},{k:"noble",wai:1},{k:"monk"},{k:"woman",wai:1}];
const exam=(u,i)=>D3.exam(u,Array.from({length:5},(_,j)=>EL[j]),i||0);
const boss=(lv,n)=>({n,open:()=>hell(lv),stop:2,k:"boss"+lv,hide:1,a:[-.42,-.2],d:[3.1,2.5],h:[1.05,1.25],t:[1.45,1.6],f:46});
const lord=(lv,n,o={})=>({n,open:()=>sky(lv),stop:0,k:"lord"+lv,hide:1,a:[.42,.2],d:[3.7,3.1],h:[1.3,1.45],t:[1.28,1.42],f:46,...o});
window.SH={
 a1:{n:60,open:()=>hell(8),from:-17.4,walk:2,game:1},
 a2:{...boss(8,78),a:[-.55,-.12],d:[4.4,2.2],h:[.7,1.35],t:[1.3,1.75]},
 b1:{n:140,open:()=>exam("u12"),from:3,walk:0,free:(u,m)=>[[m.x+lerpS(6.5,2.2,u),lerpS(7.5,2.2,u),m.z+lerpS(9,5.2,u)],[m.x-.2,lerpS(2.2,1.45,u),m.z-lerpS(8,3,u)]],f:50},
 c1:{n:90,open:()=>exam("u12",1),from:-3.2,walk:1,game:1},
 d1:boss(1,29),d2:boss(2,28),d3:boss(3,28),d4:boss(4,28),d5:boss(5,28),d6:boss(6,30),d7:boss(7,28),d8:boss(8,32),
 e1:lord(1,40),e2:lord(2,46,{a:[-.42,-.3],d:[4.3,3.7],h:[1.4,1.5]}),e3:lord(3,38),e4:lord(4,38),e5:lord(5,38),e6:lord(6,46),
 f1:{n:62,open:()=>D3.ws("w10",[{},{},{},{}]),from:0,walk:0,game:1},
 f2:{n:62,open:()=>D3.ws("w18",[{},{},{},{}]),from:0,walk:0,game:1},
 g1:{n:138,hide:1,open:()=>sky(4),from:5,walk:-3,free:(u,m)=>[[lerpS(.6,.2,u),lerpS(2.2,4.6,u),lerpS(6.5,9.5,u)],[0,lerpS(3.2,4.4,u),-14]],f:52}
};
const lerpS=(a,b,u)=>{u=u*u*(3-2*u);return a+(b-a)*u;};
const ez=(a,b,u)=>a+(b-a)*(1-Math.pow(1-u,2));
window.SETUP=async(id,g)=>{ const s=SH[id]; window.__f=0; await D3.player({g:g||"m",lv:12,aura:null}); const ok=await s.open(); await new Promise(r=>setTimeout(r,250));
 const D=D3.dbg;
 if(s.stop!=null){ const z=D3.dbg.at(s.stop); D.place(z+.01); D3.walkTo(s.stop); } else if(s.from!=null){ D.place(s.from); if(s.walk>=0) D3.walkTo(s.walk); }
 for(let i=0;i<14;i++){ D.step(.05); await new Promise(r=>setTimeout(r,25)); } if(s.stop!=null) for(let i=0;i<50;i++) D.step(.05);
 return ok; };
window.FRAME=(id,f,q)=>{ const s=SH[id], D=D3.dbg, u=s.n>1?f/(s.n-1):0; if(f>window.__f||!f){ for(let k=0;k<Math.max(1,f-window.__f);k++) D.step(1/30); window.__f=f; }
 const mv=D3.dbg.me&&D3.dbg.me(); if(mv) mv.visible=!s.hide;
 if(!s.game){ let p,t; if(s.k){ const o=D.S.children.find(x=>x.userData.k===s.k); if(!o) return "NO "+s.k; const a=o.rotation.y+ez(s.a[0],s.a[1],u), d=ez(s.d[0],s.d[1],u), n=o.position; p=[n.x+Math.sin(a)*d,n.y+ez(s.h[0],s.h[1],u),n.z+Math.cos(a)*d]; t=[n.x,n.y+ez(s.t[0],s.t[1],u),n.z]; } else [p,t]=s.free(u,mv.position); D.C.fov=s.f; D.C.updateProjectionMatrix(); D.cam(p,t); }
 D.draw(); return document.getElementById("c").toDataURL("image/jpeg",q||.92); };
