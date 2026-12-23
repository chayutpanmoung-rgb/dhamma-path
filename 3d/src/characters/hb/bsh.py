# ภาพตรวจ: python3 bsh.py <key> out.png "idle,.1,.0,5.4,.98,300;..." [สูง] [สีพื้น] [โฟลเดอร์]
import asyncio,http.server,threading,sys,os
from playwright.async_api import async_playwright
class H(http.server.SimpleHTTPRequestHandler):
    def __init__(s,*a,**k): super().__init__(*a,directory="/home/claude/real",**k)
    def translate_path(s,p): return "/tmp/hb/web/"+p.split("/")[-1].split("?")[0] if p.startswith("/web/lord") else super().translate_path(p)
    def log_message(s,*a): pass
sv=http.server.ThreadingHTTPServer(("127.0.0.1",0),H);threading.Thread(target=sv.serve_forever,daemon=True).start()
k,out,v=sys.argv[1:4];h=int(sys.argv[4]) if len(sys.argv)>4 else 640;bg=sys.argv[5] if len(sys.argv)>5 else '';W=sum(int(a.split(',')[5]) for a in v.split(';'))
async def m():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader"]);g=await b.new_page(viewport={"width":W,"height":h});await g.goto(f"http://127.0.0.1:{sv.server_port}/sh/b.html?k={k}&v={v}&h={h}&bg={bg}");await g.wait_for_function("/^(ok|ERR)/.test(document.title)",timeout=170000);print(await g.title());await g.wait_for_timeout(200);await g.screenshot(path=out);await b.close()
asyncio.run(m())
