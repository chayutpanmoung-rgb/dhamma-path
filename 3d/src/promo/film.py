# python3 film.py still "a1:0 a1:1 ..." out.jpg | film ids...
import asyncio,sys,http.server,threading,io,os,base64,time
from PIL import Image
from playwright.async_api import async_playwright
class H(http.server.SimpleHTTPRequestHandler):
    def __init__(s,*a,**k): super().__init__(*a,directory="/home/claude/vid/site",**k)
    def log_message(s,*a): pass
sv=http.server.ThreadingHTTPServer(("127.0.0.1",0),H); threading.Thread(target=sv.serve_forever,daemon=True).start(); U=f"http://127.0.0.1:{sv.server_port}/dev.html"
M=sys.argv[1]; W,Hh=(540,960) if M=="still" else (1080,1920)
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader","--ignore-gpu-blocklist"]); pg=await b.new_page(viewport={"width":W,"height":Hh}); pg.on("pageerror",lambda e:print("ERR",str(e)[:400]))
        await pg.goto(U); await pg.add_script_tag(path="/home/claude/vid/shots.js"); g=lambda s:Image.open(io.BytesIO(base64.b64decode(s.split(",")[1]))).convert("RGB")
        if M=="still":
            im=[]; cur=None
            for q in sys.argv[2].split():
                k,u=q.split(":"); n=await pg.evaluate("k=>SH[k].n",k)
                if k!=cur: print(k,await pg.evaluate("k=>SETUP(k)",k)); cur=k
                f=round(float(u)*(n-1)); r=await pg.evaluate("([k,f])=>FRAME(k,f)",[k,f])
                if not r.startswith("data"): print(k,r); continue
                im.append(g(r))
            n=min(len(im),8); R=(len(im)+n-1)//n; o=Image.new("RGB",(n*300,R*533)); [o.paste(x.resize((300,533)),(i%n*300,i//n*533)) for i,x in enumerate(im)]; o.save(sys.argv[3],quality=88)
        else:
            for k in sys.argv[2:]:
                d=f"/home/claude/vid/fr/{k}"; os.makedirs(d,exist_ok=True); n=await pg.evaluate("k=>SH[k].n",k); await pg.evaluate("k=>SETUP(k)",k); t=time.time()
                for f in range(n):
                    r=await pg.evaluate("([k,f])=>FRAME(k,f)",[k,f]); open(f"{d}/{f:04d}.jpg","wb").write(base64.b64decode(r.split(",")[1]))
                print(k,n,round((time.time()-t)/n,2),"s/f",flush=True)
        await b.close()
asyncio.run(main())
