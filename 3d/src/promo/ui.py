import asyncio,subprocess,os,sys
from playwright.async_api import async_playwright
PT=9950; sv=subprocess.Popen(["node","/home/claude/d3/mock/srv.js",str(PT)],stdout=subprocess.PIPE); sv.stdout.readline(); B=f"http://127.0.0.1:{PT}"; ST=len(sys.argv)>1
Q="เพื่อนยืมเงินแล้วลืมคืน เราควรพูดกับเพื่อนอย่างไร จึงจะตรงกับหลัก “ปิยวาจา”"; O=["ทักถามตรง ๆ ด้วยถ้อยคำสุภาพ","โพสต์ต่อว่าให้คนอื่นเห็น","พูดประชดให้เพื่อนอาย","ไม่พูด แต่เอาไปเล่าต่อ"]
async def m():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader","--ignore-gpu-blocklist"])
        ctx=await b.new_context(viewport={"width":405,"height":720},device_scale_factor=2.6667); pg=await ctx.new_page(); er=[]; pg.on("pageerror",lambda e:er.append(str(e)[:200])); await ctx.route("**/fonts.g*",lambda r:r.continue_())
        await pg.add_init_script("window.__hold=1;localStorage.setItem('dh2:me',JSON.stringify({key:'ทดสอบ|1',token:'mock',name:'x',room:'ทดสอบ',noHold:true,at:Date.now(),api:'%s/api'}))"%B)
        await pg.goto(B+"/index.html?api="+B+"/api"); await pg.wait_for_function("window.D3&&document.querySelector('#app .unit')",timeout=90000)
        await pg.evaluate("()=>{startExam('u12')}"); await pg.wait_for_timeout(500); await pg.evaluate("document.querySelector('#mbox button')&&document.querySelector('#mbox button').click()"); await pg.wait_for_timeout(500); await pg.evaluate("document.querySelector('#medK')&&document.querySelector('#medK').click()")
        for _ in range(300):
            if await pg.evaluate("!!document.querySelector('#chok')&&!document.body.classList.contains('d3walk')&&!document.getElementById('d3f').classList.contains('on')"): break
            await pg.evaluate("if(window.D3&&D3.ok()) for(let i=0;i<8;i++) D3.dbg.step(.05)"); await pg.wait_for_timeout(50)
        await pg.evaluate("""([Q,O])=>{ [...document.body.querySelectorAll('*')].filter(e=>/โหมดทดสอบของครู/.test(e.textContent)&&getComputedStyle(e).position==='fixed').forEach(e=>e.style.display='none'); const h=[...document.styleSheets];
          document.querySelector('.qtext').textContent=Q; const b=[...document.querySelectorAll('#opts .opt')], r=b.findIndex(x=>/\\*/.test(x.innerText)), ord=[O[1],O[2],O[3]]; let n=0; [...document.body.querySelectorAll('button,div')].filter(e=>/^ภาพ: /.test(e.textContent.trim())&&e.children.length===0).forEach(e=>e.style.display='none'); b.forEach((x,i)=>{ const k=x.querySelector('.k').outerHTML; x.innerHTML=k+(i===r?O[0]:ord[n++]); }); window.__r=r; }""",[Q,O])
        await pg.add_style_tag(content="#d3n{top:12px!important}")
        await pg.evaluate("for(let i=0;i<60;i++) D3.dbg.step(.05); D3.dbg.draw()"); print(await pg.evaluate("[document.getElementById('app').getBoundingClientRect().top,getComputedStyle(document.getElementById('d3n')).cssText.length,window.__r,document.querySelectorAll('#opts .opt')[window.__r].getBoundingClientRect().top]"))
        await pg.screenshot(path="uif/s0.png")
        await pg.evaluate("document.getElementById('app').style.visibility='hidden'"); await pg.evaluate("D3.dbg.draw()"); await pg.screenshot(path="uif/bg.png"); await pg.evaluate("document.getElementById('app').style.visibility=''")
        await pg.evaluate("document.querySelectorAll('#opts .opt')[window.__r].click()"); await pg.wait_for_timeout(300); await pg.screenshot(path="uif/s1.png")
        await pg.evaluate("document.querySelector('#chok').click()"); await pg.wait_for_timeout(900); print(await pg.evaluate("document.querySelector('#qres').innerHTML")); await pg.evaluate("document.getElementById('app').scrollTop=9999"); await pg.wait_for_timeout(200); await pg.screenshot(path="uif/s2.png"); print(er); await b.close()
try: asyncio.run(m())
finally: sv.kill()
