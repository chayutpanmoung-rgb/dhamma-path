# ภาพตรวจฉาก: python3 shot.py out.jpg "exam:u12:3 exam:u12:10t under:1:0:0 ..." [WxH]
import asyncio,sys,http.server,threading,io
from PIL import Image
from playwright.async_api import async_playwright
class H(http.server.SimpleHTTPRequestHandler):
    def __init__(s,*a,**k): super().__init__(*a,directory="/home/claude/d3/out",**k)
    def log_message(s,*a): pass
sv=http.server.ThreadingHTTPServer(("127.0.0.1",0),H); threading.Thread(target=sv.serve_forever,daemon=True).start(); U=f"http://127.0.0.1:{sv.server_port}/dev.html"
W,Hh=(int(x) for x in (sys.argv[3] if len(sys.argv)>3 else "390x780").split("x")); Qs=sys.argv[4] if len(sys.argv)>4 else ""
JS=r'''async ([kind,a,b,c])=>{ const E=[{k:"elder",wai:1},{k:"smonk"},{k:"noble",wai:1},{k:"monk"},{k:"woman",wai:1}], t=/t$/.test(c||b), n=x=>parseFloat(x); await D3.player({g:kind==="exam"?"tm":(+b?"tf":"m")}); const adv=s=>{ for(let i=0;i<s*20;i++) D3.dbg.step(.05); };
 if(kind==="exam"){ const L=Array.from({length:22},(_,i)=>E[(i/4.5|0)%5]); await D3.exam(a,L,Math.max(0,n(b)-1)); if(/end/.test(b)){ D3.dbg.place(-120); adv(1); } else { const w=D3.walkTo(n(b)); if(t){ for(let k=0;k<12;k++){ adv(1); await new Promise(r=>setTimeout(r,20)); } D3.sheet(innerHeight*.5); adv(4); } else adv(1.4); } }
 if(kind==="under"){ const g=+b?[{k:"elder"},{k:"elder"},{k:"elder"}]:[{k:"guard",o:{spear:1}},{k:"guard",o:{spear:1}},{k:"guard",o:{spear:1,size:1.25}}]; await D3.under(+a,!!+b,g,+b?{k:"elder",o:{spear:"staff"}}:{k:"smonk",fly:1,act:"wai"}); await new Promise(r=>setTimeout(r,300)); const z=n(c); if(c==='climb'){ D3.dbg.place(-22); D3.climb(); await new Promise(r=>setTimeout(r,60)); adv(5.2); } else { D3.dbg.place(z); D3.walkTo(z>-7?0:z>-14?1:2); adv(.9); } }
 if(kind==="over"){ await D3.over(+a,!!+b,[+b?{k:"elder"}:{k:"deva",wai:1,o:{halo:"#fff0b0"}}],+b?[{k:"noble",wai:1},{k:"woman",wai:1}]:[{k:"devi",wai:1,fly:2,o:{halo:"#fff0b0"}},{k:"deva",wai:1,fly:2}]); await new Promise(r=>setTimeout(r,500)); if(c==='climb'){ D3.dbg.place(-9.2); D3.climb(); await new Promise(r=>setTimeout(r,60)); adv(6.5); } else { D3.dbg.place(n(c)); D3.walkTo(0); adv(.9); if(c==='-1.6'){ const v=D3.dbg.S.children.find(o=>o.userData.k==='devi'); if(v){ const p=v.position; D3.dbg.cam([p.x+1.5,p.y+1.35,p.z+1.7],[p.x,p.y+1,p.z]); D3.dbg.draw(); window.KEEP=1; } } } }
 if(kind==="aura"){ const AC=[null,"#fff1c2","#ffd98a","#ffc35c","#ffb03a","#ffe066"]; await D3.player({g:a,st:+b,lv:[4,8,12,18,25,32][+b],aura:AC[+b]}); await D3.exam(/^u/.test(c)?c.slice(0,4).replace(/t|b/,''):"u12",Array.from({length:22},()=>({k:"elder"})),0); D3.dbg.place(-3); const w=D3.walkTo(2); adv(3.4); if(/b$/.test(c)){ D3.burst(); adv(.75); } }
 if(kind==="face"){ await D3.player({g:a,face:+b,glasses:c==="g",skin:c==="s"?"#a8754c":null}); await D3.dress(); D3.sheet(innerHeight*.5,40); adv(1.5); }
 if(kind==="ws"){ const PL={w10:["ห้องเก็บคัมภีร์","ลานสังคายนา","กระดานข่าวหน้าวัด","ศาลาเผยแผ่"],w11:["ลานโรงเรียน","ตลาดนัดเย็น","ริมน้ำส่องใจ","ศาลาตั้งปณิธาน"],w12:["ลานสมาธิ","กุฏิพระวิปัสสนาจารย์","ทางเดินจงกรม","บ้านของฉัน"],w13:["ใต้ต้นโพธิ์","ร้านกาแฟออนไลน์","หอพักของเต้ย","ริมน้ำปล่อยวาง"],w14:["ลานพระสาวก","ถ้ำต้นคดปลายตรง","เมืองในยุคของเรา","กระจกส่องใจ"],w16:["กระดานข่าวชุมชน","ลานทิศ 6","ลานงานบวช","ศาลาอุบาสกวัยรุ่น"],w17:["บ้านต้นข้าววันทำบุญ","ท่ารถสองแถว","ชานเรือนรับแขก","ลานจิตอาสา"],w18:["ห้องภาพหลักฐาน","มุมแฟนคลับ","ริมน้ำหลังน้ำท่วม","มุมเรื่องของฉัน"],w19:["หน้าห้องเรียน","โต๊ะงานเลี้ยงส่งท้าย","ทางแยกเหมาะหรือไม่","ลานกิจกรรมร่วมมือ"],w20:["หน้ามัสยิด","ลานแบ่งปัน","ห้องเรียน ม.4/2","หน้าโบสถ์คริสต์"],w21:["หน้าคุรุดวารา","กำแพงโพสต์","ซุ้มรู้จักเพื่อน","กระจกมองตน"],w15:["หอเกียรติยศ","สตูดิโอเผยแผ่","ชุมชนอุตรดิตถ์","ลานความเสมอภาค"]}; await D3.ws(a,PL[a].map(q=>({k:"smonk",place:q}))); await new Promise(r=>setTimeout(r,400)); if(b==="v"){ const q=D3.dbg.foc()[+c], k=q.R*1.25+3.2; D3.dbg.place(-6-11*(+c)+4); D3.walkTo(+c); adv(.4); D3.dbg.cam([q.x+Math.sin(q.ry)*k-1,2.7,q.z+Math.cos(q.ry)*k],[q.x,1.7,q.z]); D3.dbg.draw(); window.KEEP=1; } else if(b==="end"){ D3.dbg.place(-39); D3.end(); adv(+c||2); } else if(b==="start"){ adv(.3); } else { if(+b) D3.dbg.place(-6-11*(+b)+5); const w=D3.walkTo(+b); if(c==="t"){ for(let k=0;k<9;k++){ adv(1); await new Promise(r=>setTimeout(r,20)); } D3.sheet(innerHeight*.45,60); adv(3); } else adv(.8); } }
 await new Promise(r=>setTimeout(r,250)); if(window.KEEP){ D3.dbg.draw(); window.KEEP=0; return ""; } if(!window.KEEP){ D3.dbg.step(.05); D3.dbg.draw(); } D3.dbg.draw(); window.KEEP=0; return JSON.stringify(D3.dbg.info()); }'''
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader","--ignore-gpu-blocklist"]); pg=await b.new_page(viewport={"width":W,"height":Hh}); pg.on("pageerror",lambda e:print("ERR",str(e)[:600])); pg.on("console",lambda m:print("LOG",m.text[:700]) if m.type in("error","warning") and "GPU stall" not in m.text else None); await pg.goto(U+Qs); im=[]
        for q in sys.argv[2].split():
            a=(q.split(":")+["","",""])[:4]
            try: print(q,await asyncio.wait_for(pg.evaluate(JS,a),150))
            except Exception as e: print(q,"FAIL",str(e)[:500]); continue
            im.append(Image.open(io.BytesIO(await pg.screenshot())).convert("RGB"))
        if im:
            n=min(len(im),max(1,1960//im[0].width)); r=(len(im)+n-1)//n; o=Image.new("RGB",(n*im[0].width,r*im[0].height)); [o.paste(x,((i%n)*x.width,(i//n)*x.height)) for i,x in enumerate(im)]; o.save(sys.argv[1],quality=86)
        await b.close()
asyncio.run(main())
