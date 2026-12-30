# Natural spawning, no forced rolls: which types exist in the arena after 150 s of game time?
import pathlib,tempfile
from playwright.sync_api import sync_playwright
R=pathlib.Path(__file__).resolve().parent.parent;H=pathlib.Path(tempfile.gettempdir())/'ne_sp.html'
H.write_text((R/'index.html').read_text(encoding='utf-8').replace("showOverlay('start');\n})();","showOverlay('start');window.T=c=>eval(c);\n})();"),encoding='utf-8')
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page();g.goto(H.as_uri())
    r=g.evaluate("c=>T(c)","""(()=>{const n={fast:0,tank:0,cut:0,charge:0};let max=0;for(let k=0;k<100;k++){reset();running=true;const seen={};for(let i=0;i<150*30;i++){invuln=9;update(1/30);if(i%30==0){max=Math.max(max,enemies.length);for(const e of enemies)if(e.type)seen[e.type]=1}}for(const t in seen)n[t]++}running=false;return{...n,max}})()""")
    print('runs out of 100 containing each type:',r)
    ok=all(r[t]>=99 for t in('fast','tank','cut','charge')) and r['max']<=34;print('PASS' if ok else 'FAIL','all four types appear, cap 34 held');b.close()
