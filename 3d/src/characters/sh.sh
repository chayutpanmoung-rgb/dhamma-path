cd /home/claude/real; npx esbuild sh.js --bundle --minify --format=iife --target=es2020 --outfile=sh/app.js --log-level=warning; echo '<!DOCTYPE html><meta charset=utf-8><link rel=icon href="data:,"><style>body{margin:0}canvas{display:block}</style><canvas id=c></canvas><script src=/sh/app.js></script>' > sh/i.html
python3 - "$1" "$2" "$3" <<'P'
import asyncio,http.server,threading,sys
from playwright.async_api import async_playwright
class H(http.server.SimpleHTTPRequestHandler):
    def __init__(s,*a,**k): super().__init__(*a,directory="/home/claude/real",**k)
    def log_message(s,*a): pass
sv=http.server.ThreadingHTTPServer(("127.0.0.1",0),H); threading.Thread(target=sv.serve_forever,daemon=True).start(); k=sys.argv[1]; n=len(k.split(','))
async def m():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader"]); g=await b.new_page(viewport={"width":2240 if n>1 else 1120,"height":520*((n+1)//2)})
        await g.goto(f"http://127.0.0.1:{sv.server_port}/sh/i.html?k={k}"+(f"&d={sys.argv[3]}" if sys.argv[3] else "")); await g.wait_for_function("/^(ok|ERR)/.test(document.title)",timeout=170000); print(await g.title()); await g.wait_for_timeout(300); await g.screenshot(path=sys.argv[2]); await b.close()
asyncio.run(m())
P
