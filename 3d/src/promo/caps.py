import asyncio,json
from playwright.async_api import async_playwright
FN="".join("@font-face{font-family:K;font-weight:%d;src:url(file:///home/claude/vid/k2d/package/files/k2d-%s-%d-normal.woff2)%s}"%(w,s,w,";unicode-range:U+0E00-0E7F,U+200B" if s=="thai" else ";unicode-range:U+0000-00FF,U+2000-206F") for w in(600,700,800) for s in("thai","latin"))
CSS=FN+"""*{margin:0;box-sizing:border-box}body{width:1080px;height:1920px;font-family:K;color:#fff;position:relative;background:transparent;text-align:center}
.t{position:absolute;left:60px;right:60px;top:225px;font-weight:800;font-size:84px;line-height:1.32;text-shadow:0 3px 6px rgba(20,8,0,.9),0 0 34px rgba(20,8,0,.75),0 0 80px rgba(20,8,0,.5);white-space:nowrap}
.t b{color:#ffd873}.big{font-size:104px}.t small{display:block;font-size:56px;font-weight:700;margin-top:6px}
.c{position:absolute;left:50%;transform:translateX(-50%);bottom:330px;white-space:nowrap;padding:16px 46px 20px;border-radius:26px;font-weight:800;font-size:72px;line-height:1.3;background:linear-gradient(180deg,rgba(74,12,6,.92),rgba(38,4,2,.92));border:3px solid #e8a94a;box-shadow:0 10px 40px rgba(0,0,0,.45)}
.c small{display:block;font-size:48px;font-weight:700;color:#ffd58a}.c.s{background:linear-gradient(180deg,rgba(255,250,236,.96),rgba(252,234,190,.96));color:#6b3d08;border-color:#dba13a}.c.s small{color:#a86a12}
.grad{position:absolute;left:0;right:0;top:0;height:900px;background:linear-gradient(180deg,rgba(24,10,2,.62),rgba(24,10,2,.4) 45%,transparent)}
.gl{height:760px;background:linear-gradient(180deg,rgba(40,18,4,.4),rgba(40,18,4,.26) 50%,transparent)}
.title{position:absolute;left:0;right:0;top:400px;font-weight:800;font-size:126px;white-space:nowrap;line-height:1.28;color:#fff3cf;text-shadow:0 4px 0 #8a4a08,0 8px 30px rgba(60,20,0,.85),0 0 90px rgba(60,20,0,.6)}
.sub{position:absolute;left:0;right:0;top:620px;font-weight:700;font-size:58px;line-height:1.4;text-shadow:0 3px 8px rgba(40,15,0,.95),0 0 40px rgba(40,15,0,.8)}
.end{position:absolute;left:90px;right:90px;top:500px;padding:70px 30px 64px;border-radius:44px;background:rgba(255,251,238,.93);border:5px solid #d9a03a;box-shadow:0 20px 90px rgba(120,70,0,.4);color:#6b3d08}
.end h1{font-weight:800;white-space:nowrap;font-size:102px;line-height:1.3;color:#b5560f}.end p{font-weight:700;font-size:52px;line-height:1.5}.end hr{width:240px;border:0;border-top:5px solid #d9a03a;margin:30px auto}.end h2{font-weight:800;font-size:64px;line-height:1.45}"""
G='<div class="grad"></div>'; GL='<div class="grad gl"></div>'
HN=["สัญชีพนรก","กาฬสุตตนรก","สังฆาตนรก","โรรุวนรก","มหาโรรุวนรก","ตาปนนรก","มหาตาปนนรก","อเวจีมหานรก"]
SN=[("จาตุมหาราชิกา","ท้าวเวสสุวรรณ"),("ดาวดึงส์","พระอินทร์"),("ยามา","ท้าวสุยาม"),("ดุสิต","ท้าวสันดุสิต"),("นิมมานรดี","ท้าวสุนิมมิต"),("ปรนิมมิตวสวัตดี","ท้าววสวัตดี")]
C={"A1":'<div class="t big">ถ้าสอบวิชา<br>พระพุทธศาสนาแล้ว</div>',"A2":'<div class="t big" style="top:1230px"><b>ตกนรก</b>ขึ้นมาจริง ๆ<br>จะเป็นยังไง</div>',
"B":G+'<div class="title">เส้นทางแห่งธรรม</div><div class="sub">เกมสอบท้ายหน่วย<br>วิชาพระพุทธศาสนา ม.4</div>',
"C1":GL+'<div class="t">เลือกตัวละคร<br>แล้ว<b>ออกเดิน</b></div>',"C2":'<div class="t" style="top:150px">ตอบคำถามของคน<br>ที่<b>เจอระหว่างทาง</b></div>',
"D1":G+'<div class="t">คะแนนไม่ถึง 18 จาก 30<br><b>ต้องลงนรก 8 ขุม</b></div>',"D2":G+'<div class="t">ตอบผ่านบอสประจำขุม<br><b>ถึงจะไต่กลับขึ้นมาได้</b></div>',
"E1":GL+'<div class="t">ได้ 20 คะแนนขึ้นไป<br><b>ได้ขึ้นสวรรค์ 6 ชั้น</b></div>',"E2":GL+'<div class="t">ตอบคำถามเทพประจำชั้น<br><b>เก็บคะแนนโบนัส</b></div>',
"F1":GL+'<div class="t">ใบงานก็ทำในเกมได้<br><b>เดินทำทีละจุด</b></div>',"F2":GL+'<div class="t">ส่วนครูดูคะแนน<br><b>ทุกห้องได้จากชีต</b></div>',
"G":'<div class="end"><h1>เส้นทางแห่งธรรม</h1><p>เกม 3 มิติ วิชาพระพุทธศาสนา ม.4</p><hr><h2>ครูชยุตม์ ปั้นม่วง</h2><p>โรงเรียนอุตรดิตถ์</p></div>'}
for i,h in enumerate(HN): C[f"d{i+1}"]=f'<div class="c"><small>ขุมที่ {i+1}</small>{h}</div>'
for i,(a,b) in enumerate(SN): C[f"e{i+1}"]=f'<div class="c s"><small>ชั้นที่ {i+1} {a}</small>{b}</div>'
async def m():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome"); pg=await b.new_page(viewport={"width":1080,"height":1920}); open("cap/x.html","w").write("<meta charset=utf-8><style>"+CSS+"</style><body></body>"); await pg.goto("file:///home/claude/vid/cap/x.html")
        for k,h in C.items():
            await pg.evaluate("async h=>{document.body.innerHTML=h;await document.fonts.ready;await new Promise(r=>setTimeout(r,120));}",h); w=await pg.evaluate("[...document.querySelectorAll('.t,.c,.title,.sub,.end h1')].map(e=>[e.className||e.tagName,e.scrollWidth,Math.round(e.getBoundingClientRect().width),Math.round(e.getBoundingClientRect().bottom)])"); print(k,w); await pg.screenshot(path=f"cap/{k}.png",omit_background=True)
        await b.close()
asyncio.run(m())
