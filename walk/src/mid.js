/* ---------- เครื่องยนต์ภาพ ---------- */
let VIEW="hi"; try{ VIEW=localStorage.getItem("dh4:view")||"hi"; }catch(e){} if(Q.has("low")) VIEW="low"; if(Q.has("off")) VIEW="off";
let LOW=VIEW==="low", R=null, SCALE=1, PR=1;
try{ R=new THREE.WebGLRenderer({canvas:$("cv"),antialias:!LOW,powerPreference:"high-performance"}); }catch(e){ VIEW="off"; $("view").disabled=true; }
if(R){ R.toneMapping=THREE.ACESFilmicToneMapping; R.shadowMap.enabled=!LOW; R.shadowMap.type=THREE.PCFSoftShadowMap; }
const S=new THREE.Scene(); S.fog=new THREE.Fog("#000",15,46);
const C=new THREE.PerspectiveCamera(52,1,.1,160);
function fit(){ const w=innerWidth,h=innerHeight; PR=Math.min(LOW?1:1.75,devicePixelRatio||1)*SCALE; if(R){ R.setPixelRatio(PR); R.setSize(w,h,false); } C.aspect=w/h; C.fov=w<h?56:44; C.updateProjectionMatrix(); } addEventListener("resize",fit); fit();
const hemi=new THREE.HemisphereLight("#fff","#888",1.5), fill=new THREE.DirectionalLight("#fff0e0",1.1), key=new THREE.DirectionalLight("#fff",2.5), rim=new THREE.DirectionalLight("#fff",1.5);
S.add(hemi,fill,fill.target,key,key.target,rim); key.castShadow=true; key.shadow.mapSize.set(1024,1024); Object.assign(key.shadow.camera,{left:-11,right:11,top:11,bottom:-11,near:1,far:40}); key.shadow.bias=-.0008; key.shadow.normalBias=.03; rim.position.set(5,4,-10);
