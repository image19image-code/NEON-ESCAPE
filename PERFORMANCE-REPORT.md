# Performance, V1.0.0 (same game code as rc3, where measured)
Headless Chromium 159, Linux VM, software rendering, 390x844, DPR 2. Player NOT invincible: a script played through the real key handlers.
| seconds | FPS | p95 ms | enemies | particles | level | JS heap MB |
|--|--|--|--|--|--|--|
|44|60|16.7|28|0|3|2.48|
|88|60|16.7|34|16|5|2.61|
|132|60|16.7|34|0|8|2.62|
|176|60|16.8|34|0|10|2.62|
|220|60|16.7|34|0|13|2.57|
Heap at start 2.01 MB (forced GC before each reading). Peak particles 39. Graphics memory not measured. 5 and 10 minute sessions UNVERIFIED.
The run ended by the script stopping: the player then died and game over was saved.

---
History (earlier builds):
# Performance
Environment: headless Chromium 159, Linux VM, software rendering. No physical device.
## Stress run, final renderer (390x844, DPR 2, up to 34 enemies, particle bursts, player invincible, 264 s)
FPS 59.5-60.0; frame p95 16.7-16.8 ms; JS heap after forced GC 1.45 MB at start, 1.54-1.56 MB after. Graphics memory not measured.
The CSS change for landscape was made after this run; it does not apply at this viewport.
## Profile (30 forced draws, 34 enemies)
All 6.1 ms; without glow 2.0 ms; without grid 4.4 ms.
## Rejected optimisation (30 s, alternating order)
Cached sprites: 53.0, 54.8, 57.4 FPS. Original renderer: 59.0, 59.0, 59.8 FPS. Reverted.
The earlier 39 FPS reading was not reproduced; cause not established.
