import pathlib,tempfile,json
from playwright.sync_api import sync_playwright
R=pathlib.Path(__file__).resolve().parent.parent;H=pathlib.Path(tempfile.gettempdir())/'ne_play.html'
H.write_text((R/'index.html').read_text(encoding='utf-8').replace("showOverlay('start');\n})();","showOverlay('start');window.T=c=>eval(c);\n})();"),encoding='utf-8')
with sync_playwright() as p:
    b=p.chromium.launch(args=['--enable-precise-memory-info']);g=b.new_page(viewport={'width':390,'height':844},device_scale_factor=2,has_touch=True,is_mobile=True)
    err=[];g.on('pageerror',lambda e:err.append(str(e)));g.goto(H.as_uri());g.add_script_tag(path=str(R/'tests/bot.js'))
    c=g.context.new_cdp_session(g)
    def heap():c.send('HeapProfiler.collectGarbage');return round(c.send('Runtime.getHeapUsage')['usedSize']/1048576,2)
    g.click('#startBtn');g.evaluate('bot()');print('heap0',heap())
    for i in range(1,6):
        g.wait_for_timeout(44000)
        d=g.evaluate("(()=>{const a=S.frames.splice(0).sort((x,y)=>x-y);return{fps:+(1000*a.length/a.reduce((s,v)=>s+v,0)).toFixed(1),p95:+a[a.length*.95|0].toFixed(1),enemies:T('enemies.length'),particles:T('particles.length'),level:T('level')}})()")
        print(i*44,d,heap(),flush=True)
    g.evaluate("STOP=true");g.wait_for_function("!T('running')",timeout=40000);g.wait_for_timeout(500);g.screenshot(path=str(H.parent/"real_over.png"))
    print(json.dumps(g.evaluate("({runs:S.runs,types:Object.keys(S.types),shieldFrames:S.shield,maxEnemies:S.maxE,maxParticles:S.maxP,stats:localStorage.neonEscapeStats,best:localStorage.neonEscapeBest,line:document.querySelector('#statsLine').textContent})")),'errors',err)
    b.close()
