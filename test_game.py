import pathlib,tempfile
from playwright.sync_api import sync_playwright
ROOT=pathlib.Path(__file__).resolve().parent.parent
H=pathlib.Path(tempfile.gettempdir())/'ne_h.html'
src=open(ROOT/'index.html',encoding='utf-8').read()
# test-only copy with access to the game's closure
open(H,'w',encoding='utf-8').write(src.replace("showOverlay('start');\n})();","showOverlay('start');window.T=c=>eval(c);\n})();"))
def ok(n,c,x=''):print('PASS' if c else 'FAIL',n,x)
with sync_playwright() as p:
    b=p.chromium.launch(args=['--enable-precise-memory-info','--autoplay-policy=user-gesture-required'])
    def page(**k):
        g=b.new_page(**k);g.err=[];g.on('pageerror',lambda e:g.err.append(str(e)));g.on('console',lambda m:m.type=='error' and g.err.append(m.text))
        g.goto(H.as_uri());return g
    g=page();T=lambda c:g.evaluate('c=>T(c)',c)
    ok('no AudioContext before gesture',T('!audioCtx'))
    g.click('#startBtn');ok('audio running after start',T('audioCtx&&audioCtx.state')=='running')
    T('running=false')  # step manually below
    def base(): T("running=true;reset();running=false;enemies=[];gems=[];invuln=0;level=3;spawnClock=-999;gemClock=-999;orbClock=-999;elapsed=36")
    def step(n): T(f"for(let i=0;i<{n};i++)update(1/60)")
    for typ,lv in [('fast',2),('tank',3),('cut',4),('charge',5)]:
        base();T(f"(()=>{{level={lv};elapsed={18*(lv-1)};const r=Math.random;Math.random=()=>({dict(fast=.1,tank=.3,cut=.45,charge=.55)[typ]});spawnEnemy();Math.random=r}})()")
        ok(f'{typ} spawns at level {lv}',T('enemies[0].type')==typ,T('[enemies[0].r,Math.round(enemies[0].speed)]'))
        T("running=true;enemies[0].x=player.x-200;enemies[0].y=player.y;invuln=0");step(360);ok(f'{typ} reaches and damages player',T('lives')<3)
    base();T("enemies=[{x:100,y:450,r:15,speed:90,phase:0,type:'charge',t:2.35,color:'#f0f'}];running=true");step(10);x=T('enemies[0].x');step(30);ok('charge stands still while warning',T('enemies[0].x')==x);step(20);ok('charge then lunges',T('enemies[0].x')-x>60)
    base();T("running=true;orb={x:player.x,y:player.y,life:8}");step(1);ok('shield activates',T('shield')>7.9)
    step(420);ok('shield still on at 7s',T('shield')>0);step(70);ok('shield expired after 8s',T('shield')==0)
    base();T("running=true;shield=8;enemies=[{x:player.x,y:player.y,r:15,speed:0,phase:0}]");step(1);ok('shield absorbs one hit',T('lives')==3 and T('shield')==0);step(70);ok('next hit costs a life',T('lives')==2)
    base();T("running=true;orbClock=21.99");step(2);ok('orb appears every 22s',T('!!orb'));step(500);ok('uncollected orb disappears',T('!orb'))
    base();T("running=true;score=0;gems=[{x:player.x,y:player.y,r:10,spin:0}]");step(1);ok('crystal gives +100',100<=T('score')<101 and T('run.gems')==1)
    T("score=1234;elapsed=65;endGame()");ok('game over screen',g.is_visible('#overlay') and g.inner_text('#score')=='1234')
    g.reload();ok('best persists after reload',g.inner_text('#best')=='1234');ok('stats persist',T('stats.gems')==1 and T('stats.time')>=65)
    g.click('#startBtn');g.wait_for_timeout(300);g.keyboard.press('p');e=T('elapsed');g.wait_for_timeout(500);ok('pause freezes time',T('elapsed')==e)
    T("pause(false);pause(true);pause(false);pause(true);pause(false)");T('window.u=0;window.f=0;const o=update;update=d=>{u++;o(d)};invuln=99;const k=()=>{f++;if(f<60)requestAnimationFrame(k)};requestAnimationFrame(k)');g.wait_for_timeout(1500);r=T('u/f');ok('single loop after rapid resume',T('u')<120,T('[u,f]'))
    g.evaluate("Object.defineProperty(document,'hidden',{value:true,configurable:true});document.dispatchEvent(new Event('visibilitychange'))");ok('tab hidden pauses (simulated event)',T('paused'))
    g.click('#startBtn');ok('resume button',not T('paused'))
    T("lives=1;invuln=0;shield=0;enemies=[{x:player.x,y:player.y,r:15,speed:0,phase:0}]");g.wait_for_timeout(200);ok('collision ends game',not T('running'))
    g.click('#startBtn');ok('restart resets',T('running&&lives==3&&score<2'));g.keyboard.press('p')
    for lang in ('ar','en'):
        if g.get_attribute('html','lang')!=lang:g.click('#languageBtn',force=True) if not g.is_visible('#overlay') else T('ui.language.click()')
        d='rtl' if lang=='ar' else 'ltr'
        for btn,name in [('#helpBtn','help'),('#setBtn','settings')]:
            g.click(btn);ok(f'{lang} {name} screen {d}',g.evaluate("getComputedStyle(dlg).direction")==d and g.is_visible('#dlgClose'));g.screenshot(path=str(H.parent)+f'/{lang}-{name}.png');g.keyboard.press('Escape');ok(f'{lang} {name} Esc closes, stays paused',not g.is_visible('#dlg') and T('paused'))
    g.click('#setBtn');g.fill('#sv','0.3');g.fill('#mv','0');ok('volume sliders apply',T('sfxVol==.3&&musicVol==0&&!musicOn'))
    T("window.n=0;const c=audioCtx.createOscillator.bind(audioCtx);audioCtx.createOscillator=()=>{n++;return c()}")
    g.click('#mute');T('beep(500)');ok('mute produces no sound',T('n')==0);g.click('#mute');ok('unmute works',T('n')>0);g.reload();ok('volumes persist',T('sfxVol==.3&&musicVol==0'));ok('desktop console clean',not g.err,g.err)
    for w,h in [(320,568),(360,640),(390,844),(844,390)]:
        m=page(viewport={'width':w,'height':h},has_touch=True,is_mobile=True,device_scale_factor=2);M=lambda c:m.evaluate('c=>T(c)',c)
        m.tap('#startBtn');M('invuln=999');box=m.locator('#game').bounding_box();d=m.locator('#dashBtn').bounding_box()
        ok(f'{w}x{h} arena {box["width"]:.0f}x{box["height"]:.0f}, controls on screen',d['y']+d['height']<=h+1 and m.evaluate('document.documentElement.scrollWidth<=innerWidth'))
        c=m.context.new_cdp_session(m);send=lambda t,pts:c.send('Input.dispatchTouchEvent',{'type':t,'touchPoints':pts})
        cx,cy=box['x']+box['width']/2,box['y']+box['height']/2;x=M('player.x')
        send('touchStart',[{'x':cx,'y':cy,'id':1}]);send('touchMove',[{'x':cx+50,'y':cy,'id':1}]);m.wait_for_timeout(300);ok(f'{w}x{h} drag moves right',M('player.x')>x+30)
        send('touchStart',[{'x':cx+50,'y':cy,'id':1},{'x':d['x']+30,'y':d['y']+30,'id':2}]);m.wait_for_timeout(50);ok(f'{w}x{h} dash with second finger',M('dashCooldown')>0)
        send('touchEnd',[]);ok(f'{w}x{h} release stops input',M('touchDirs.size')==0)
        m.wait_for_timeout(700);l=m.locator('[data-dir=left]').bounding_box();x=M('player.x');send('touchStart',[{'x':l['x']+10,'y':l['y']+10,'id':3}]);m.wait_for_timeout(400);ok(f'{w}x{h} d-pad left',M('player.x')<x);send('touchEnd',[])
        m.screenshot(path=str(H.parent)+f'/{w}.png')
        M('pause(true)');m.tap('#setBtn');ok(f'{w}x{h} settings reachable',m.is_visible('#dlgClose'));ok(f'{w}x{h} console clean',not m.err,m.err);m.close()
    # v1.0 additions
    g=page(viewport={'width':390,'height':844},has_touch=True,is_mobile=True);T=lambda c:g.evaluate('c=>T(c)',c)
    g.tap('#startBtn');T("invuln=999;score=321;lives=2;window.n=enemies.length")
    for i,(w,h) in enumerate([(844,390),(390,844)]):
        g.set_viewport_size({'width':w,'height':h});g.wait_for_timeout(300)
        ok(f'rotate {w}x{h}: state kept, paused, arena matches',T('paused&&lives==2&&Math.floor(score)>=321&&enemies.length>=n') and T('W')==(640 if w<h else 960) and T('player.x<=W&&player.y<=H'))
    g.tap('#againBtn');ok('restart asks to confirm',T('paused&&lives==2'));g.tap('#againBtn');ok('confirmed restart',T('running&&!paused&&lives==3'))
    T('pause(true)');g.tap('#homeBtn');g.tap('#homeBtn');ok('main menu',T("!running&&overlayKind=='start'"))
    ok('no spawn within 200px of cornered player',T("(()=>{player.x=15;player.y=15;for(let i=0;i<3000;i++){const p=edgePoint();if(Math.hypot(p.x-15,p.y-15)<200)return false}return true})()"))
    g.tap('#startBtn')
    for i in range(30):T('pause(true);start()')
    for i in range(20):g.set_viewport_size({'width':844 if i%2 else 390,'height':390 if i%2 else 844})
    g.wait_for_timeout(600)
    T("pause(false);invuln=999;window.u=0;window.f=0;const o=update;update=d=>{u++;o(d)};const k=()=>{f++;if(f<60)requestAnimationFrame(k)};requestAnimationFrame(k)");g.wait_for_timeout(1500);ok('one loop after 30 restarts + 20 resizes',0<T('u')<120,T('[u,f]'))
    g.evaluate("localStorage.setItem('neonEscapeBest','Infinity');localStorage.setItem('neonEscapeStats','{bad')");g.reload();ok('corrupt save ignored',g.inner_text('#best')=='0' and not g.err,g.err)
    shots=[]
    for w,h in [(320,568),(414,896),(844,390),(1366,768),(1920,1080)]:
        v=page(viewport={'width':w,'height':h},has_touch=w<900,is_mobile=w<900)
        v.screenshot(path=str(H.parent/f'm{w}.png'));v.click('#startBtn');v.wait_for_timeout(600);b_=v.locator('#game').bounding_box()
        ok(f'{w}x{h} arena fits viewport',b_['y']+b_['height']<=h+1 and v.evaluate('document.documentElement.scrollWidth<=innerWidth'),[round(b_['width']),round(b_['height'])])
        v.screenshot(path=str(H.parent/f'g{w}.png'));v.keyboard.press('p');v.screenshot(path=str(H.parent/f'p{w}.png'));ok(f'{w}x{h} console clean',not v.err,v.err);v.close()
    v=page(viewport={'width':844,'height':390},has_touch=True,is_mobile=True)
    def reach(sel):
        v.locator(sel).scroll_into_view_if_needed();r=v.locator(sel).bounding_box()
        return v.evaluate("([x,y,s])=>document.elementFromPoint(x,y)===document.querySelector(s)",[r['x']+r['width']/2,r['y']+r['height']/2,sel]) and v.evaluate("getComputedStyle(overlay).position")=='fixed'
    ok('landscape start button reachable',reach('#startBtn'));v.tap('#startBtn');v.tap('#pauseBtn')
    for q in ('#startBtn','#againBtn','#homeBtn','#setBtn'):ok(f'landscape pause {q} reachable',reach(q))
    v.close()
    b.close()
