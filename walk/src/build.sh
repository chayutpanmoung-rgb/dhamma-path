set -e; cd "$(dirname "$0")"; mkdir -p out; cat eng.part mid.js noise.part gt.part scenes.js hell.js game.js > main.js
npx esbuild main.js --bundle --minify --format=iife --target=es2019 --outfile=out/app.js --log-level=warning; cp page.html out/index.html; ls -la out | tail -2
