cd /home/claude/look && npx esbuild look.js --bundle --minify --format=iife --target=es2020 --outfile=app.js --log-level=warning && cat > s.py <<'P'
import asyncio,http.server,threading
from playwright.async_api import async_playwright
class H(http.server.SimpleHTTPRequestHandler):
    def __init__(s,*a,**k): super().__init__(*a,directory="/home/claude/look",**k)
    def log_message(s,*a): pass
sv=http.server.ThreadingHTTPServer(("127.0.0.1",0),H); threading.Thread(target=sv.serve_forever,daemon=True).start()
async def m():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader"]); g=await b.new_page(viewport={"width":1440,"height":1824}); g.on("console",lambda x:print(x.text[:300]) if x.type=="error" else None)
        await g.goto(f"http://127.0.0.1:{sv.server_port}/index.html"); await g.wait_for_function("/^(ok|ERR)/.test(document.title)",timeout=120000); print(await g.title()); await g.wait_for_timeout(500); await g.screenshot(path="/tmp/look.png"); await b.close()
asyncio.run(m())
P
timeout 170 python3 s.py
