import pathlib,tempfile
from playwright.sync_api import sync_playwright
R=pathlib.Path(__file__).resolve().parent.parent;D=pathlib.Path(tempfile.gettempdir());H=D/'ne_so.html'
H.write_text((R/'index.html').read_text(encoding='utf-8').replace("showOverlay('start');\n})();","showOverlay('start');window.T=c=>eval(c);\n})();"),encoding='utf-8')
def ok(n,c,x=''):print('PASS' if c else 'FAIL',n,x,flush=True)
tap="(()=>{const c=AudioNode.prototype.connect;AudioNode.prototype.connect=function(d,...a){if(d instanceof AudioDestinationNode){const an=window.an||(window.an=d.context.createAnalyser(),window.an);an.fftSize=2048;c.call(this,an)}return c.call(this,d,...a)}})()"
with sync_playwright() as p:
    b=p.chromium.launch()
    g=b.new_page();g.add_init_script(tap);g.goto(H.as_uri());T=lambda s:g.evaluate('c=>T(c)',s)
    g.click('#startBtn');cdp=g.context.new_cdp_session(g)
    def key(t,code,k):cdp.send('Input.dispatchKeyEvent',{'type':t,'code':code,'key':k})
    def move(keys):
        T("running=false;cancelAnimationFrame(raf);reset();running=true;enemies=[];gems=[];spawnClock=-999")
        for c,k in keys:key('keyDown',c,k)
        T("running=false;player.x=W/2;player.y=H/2;player.vx=player.vy=0;running=true;for(let i=0;i<60;i++)update(1/60)")
        r=T("[player.x-W/2,player.y-H/2]");[key('keyUp',c,k) for c,k in keys];return r
    for name,ks,sx,sy in [('arabic up',[('KeyW','ص')],0,-1),('arabic left',[('KeyA','ش')],-1,0),('arabic down',[('KeyS','س')],0,1),('arabic right',[('KeyD','ي')],1,0),('arrow up',[('ArrowUp','ArrowUp')],0,-1),('arrow right',[('ArrowRight','ArrowRight')],1,0),('arrow down',[('ArrowDown','ArrowDown')],0,1),('arrow left',[('ArrowLeft','ArrowLeft')],-1,0)]:
        x,y=move(ks);ok(name,(x>100)-(x<-100)==sx and (y>100)-(y<-100)==sy,[round(x),round(y)])
    s=abs(move([('KeyD','d')])[0]);x,y=move([('KeyD','d'),('KeyS','s')]);ok('diagonal speed equals straight',abs((x*x+y*y)**.5-s)<2,[round(s),round((x*x+y*y)**.5)])
    T("reset();running=true;enemies=[];gems=[];invuln=0;dashCooldown=0;dash()");ok('dash values: 0.16s burst, 0.36s protection, 2.1s cooldown',T('dashTime==.16&&invuln==.36&&dashCooldown==2.1'))
    T("enemies=[{x:player.x,y:player.y,r:40,speed:0,phase:0}];for(let i=0;i<20;i++){enemies[0].x=player.x;enemies[0].y=player.y;update(1/60)}");ok('no damage during dash protection',T('lives==3'))
    T("for(let i=0;i<3;i++){enemies[0].x=player.x;enemies[0].y=player.y;update(1/60)}");ok('damage after protection ends',T('lives==2'))
    T("enemies=[];const q=dashCooldown;dash()");ok('dash blocked during cooldown',T('dashTime<=0'))
    def peak():
        g.wait_for_timeout(150);T('beep(440,.5)');g.wait_for_timeout(200)
        v=g.evaluate("(()=>{const a=new Float32Array(2048);an.getFloatTimeDomainData(a);return Math.max(...a.map(Math.abs))})()");g.wait_for_timeout(600);return v
    T("running=false;sfxVol=1;soundOn=true");full=peak();T('sfxVol=.3');low=peak();T('sfxVol=0');zero=peak();T('sfxVol=1;soundOn=false');mute=peak();T('soundOn=true')
    ok('audio signal scales with volume and mute silences it',full>low>0 and zero<1e-6 and mute<1e-6,[round(v,4) for v in (full,low,zero,mute)])
    T("localStorage.clear()");g.close()
    g=b.new_page();g.clock.install();g.goto(H.as_uri())
    for i in range(10):g.click('#startBtn');g.clock.run_for(45000)
    ok('10 real deaths unlock the 10-runs achievement',g.evaluate("T('stats.runs>=10&&goals[3][1]()')"),g.evaluate("T('stats.runs')"))
    g.evaluate("T('reset();running=true;invuln=1e9;for(let i=0;i<50;i++){gems=[{x:player.x,y:player.y,r:10,spin:0}];update(1/60)}elapsed=61;endGame()')")
    ok('50 crystals, 1000 points, 60s unlock (state driven through game logic)',g.evaluate("T('goals.every(x=>x[1]())')"));g.reload();ok('achievements persist',g.evaluate("T('goals.every(x=>x[1]())')"));g.close()
    for n,w,h,m in [('desk',1366,768,False),('port',390,844,True),('land',844,390,True)]:
        g=b.new_page(viewport={'width':w,'height':h},has_touch=m,is_mobile=m);err=[];g.on('pageerror',lambda e:err.append(str(e)));g.goto(H.as_uri())
        shot=lambda s:g.screenshot(path=str(D/f'{n}-{s}.png'))
        shot('1menu')
        for i,btn in [('2set','#setBtn'),('3help','#helpBtn')]:g.click(btn);shot(i);g.click('#dlgClose')
        g.click('#startBtn');g.wait_for_timeout(900);shot('4play');g.keyboard.press('p');shot('5pause');g.keyboard.press('p')
        g.wait_for_function("!T('running')",timeout=60000);shot('6over');ok(f'{n} screens captured, no errors',not err,err);g.close()
    b.close()
from PIL import Image
for n,(cw,ch) in {'desk':(533,300),'port':(300,650),'land':(600,277)}.items():
    f=sorted(D.glob(n+'-*.png'));cols=3 if n!='port' else 6;s=Image.new('RGB',(cw*cols,ch*(len(f)//cols)),'white')
    for i,x in enumerate(f):s.paste(Image.open(x).convert('RGB').resize((cw-6,ch-6)),((i%cols)*cw,(i//cols)*ch))
    s.save(D/f'sheet-{n}.png')
