# V1.0.0 (FINAL)
Same game code as v1.0.0-rc3; documentation finalised.
Minor known limitations: the mute button is not remembered after reload (volume sliders are); landscape-phone panels scroll; late levels are harder than in rc2.

# v1.0.0-rc3
- Fixed: the 34-enemy cap (introduced in V2) stopped later enemy types appearing; the charger never appeared in 100 sampled games. A new special type now replaces the farthest plain enemy (max 2 of a type), entering from off-screen. Late levels are therefore harder than in rc2.

# v1.0.0-rc2 (from v2.1-rc1)
- Rotating during a run now keeps the run, rescales the arena and pauses.
- Pause screen: restart and main menu, each with tap-again confirmation. An abandoned run is not saved.
- Enemies no longer spawn within 200px of the player.
- Landscape phones: start and pause screens no longer clipped.
- Desktop: arena fits shorter windows.
- Reduced-motion disables screen shake; invalid saved best score is ignored.
- Tried and reverted: glow/background caching (slower in A/B runs).
