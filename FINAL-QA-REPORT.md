# Final QA report, V1.0.0
Headless Chromium 159. Game code byte-identical to v1.0.0-rc3. Touch emulated, tab hiding simulated, many states set by script through a test-only copy.
- PASS: 114 automated checks (output below).
- PASS: real-key scripted play without protection to level 13 (rc3 run).
- PASS: Arabic (rc3 run) and English (V1.0.0) screenshots at 1366x768, 390x844, 844x390; no page errors or network requests in the English run.
- BLOCKED: Firefox, WebKit/Safari, Edge.
- UNVERIFIED: physical Android/iPhone, audible sound, shield ring appearance, ARIA/contrast audit, 5/10 minute sessions.
```
PASS no AudioContext before gesture 
PASS audio running after start 
PASS fast spawns at level 2 [9, 133]
PASS fast reaches and damages player 
PASS tank spawns at level 3 [27, 64]
PASS tank reaches and damages player 
PASS cut spawns at level 4 [15.7, 118]
PASS cut reaches and damages player 
PASS charge spawns at level 5 [16.3, 128]
PASS charge reaches and damages player 
PASS charge stands still while warning 
PASS charge then lunges 
PASS shield activates 
PASS shield still on at 7s 
PASS shield expired after 8s 
PASS shield absorbs one hit 
PASS next hit costs a life 
PASS orb appears every 22s 
PASS uncollected orb disappears 
PASS crystal gives +100 
PASS game over screen 
PASS best persists after reload 
PASS stats persist 
PASS pause freezes time 
PASS single loop after rapid resume [93, 60]
PASS tab hidden pauses (simulated event) 
PASS resume button 
PASS collision ends game 
PASS restart resets 
PASS ar help screen rtl 
PASS ar help Esc closes, stays paused 
PASS ar settings screen rtl 
PASS ar settings Esc closes, stays paused 
PASS en help screen ltr 
PASS en help Esc closes, stays paused 
PASS en settings screen ltr 
PASS en settings Esc closes, stays paused 
PASS volume sliders apply 
PASS mute produces no sound 
PASS unmute works 
PASS volumes persist 
PASS desktop console clean []
PASS 320x568 arena 224x315, controls on screen 
PASS 320x568 drag moves right 
PASS 320x568 dash with second finger 
PASS 320x568 release stops input 
PASS 320x568 d-pad left 
PASS 320x568 settings reachable 
PASS 320x568 console clean []
PASS 360x640 arena 275x387, controls on screen 
PASS 360x640 drag moves right 
PASS 360x640 dash with second finger 
PASS 360x640 release stops input 
PASS 360x640 d-pad left 
PASS 360x640 settings reachable 
PASS 360x640 console clean []
PASS 390x844 arena 372x523, controls on screen 
PASS 390x844 drag moves right 
PASS 390x844 dash with second finger 
PASS 390x844 release stops input 
PASS 390x844 d-pad left 
PASS 390x844 settings reachable 
PASS 390x844 console clean []
PASS 844x390 arena 382x239, controls on screen 
PASS 844x390 drag moves right 
PASS 844x390 dash with second finger 
PASS 844x390 release stops input 
PASS 844x390 d-pad left 
PASS 844x390 settings reachable 
PASS 844x390 console clean []
PASS rotate 844x390: state kept, paused, arena matches 
PASS rotate 390x844: state kept, paused, arena matches 
PASS restart asks to confirm 
PASS confirmed restart 
PASS main menu 
PASS no spawn within 200px of cornered player 
PASS one loop after 30 restarts + 20 resizes [91, 60]
PASS corrupt save ignored []
PASS 320x568 arena fits viewport [224, 315]
PASS 320x568 console clean []
PASS 414x896 arena fits viewport [396, 557]
PASS 414x896 console clean []
PASS 844x390 arena fits viewport [382, 239]
PASS 844x390 console clean []
PASS 1366x768 arena fits viewport [858, 536]
PASS 1366x768 console clean []
PASS 1920x1080 arena fits viewport [858, 536]
PASS 1920x1080 console clean []
PASS landscape start button reachable 
PASS landscape pause #startBtn reachable 
PASS landscape pause #againBtn reachable 
PASS landscape pause #homeBtn reachable 
PASS landscape pause #setBtn reachable 
runs out of 100 containing each type: {'fast': 100, 'tank': 100, 'cut': 100, 'charge': 100, 'max': 34}
PASS all four types appear, cap 34 held
PASS arabic up [0, -247]
PASS arabic left [-247, 0]
PASS arabic down [0, 247]
PASS arabic right [247, 0]
PASS arrow up [0, -247]
PASS arrow right [247, 0]
PASS arrow down [0, 247]
PASS arrow left [-247, 0]
PASS diagonal speed equals straight [247, 247]
PASS dash values: 0.16s burst, 0.36s protection, 2.1s cooldown 
PASS no damage during dash protection 
PASS damage after protection ends 
PASS dash blocked during cooldown 
PASS audio signal scales with volume and mute silences it [0.0119, 0.0051, 0, 0]
PASS 10 real deaths unlock the 10-runs achievement 10
PASS 50 crystals, 1000 points, 60s unlock (state driven through game logic) 
PASS achievements persist 
PASS desk screens captured, no errors []
PASS port screens captured, no errors []
PASS land screens captured, no errors []
```
