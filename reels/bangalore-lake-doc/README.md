# Bellandur: the lake that caught fire (documentary reel)

Story: the Army is called in to fight a fire on a lake → how? → the lake's past → the city grows (Whitefield, Electronic City, Koramangala upstream / Flipkart) → sewage drains into one lake → IISc: soap chemicals (surfactants) make the foam, industrial oils make it flammable → 2015, 2016, 2017 fires → 2018 Army → "Every area was once something else. Even the lake." (loops to frame 0).

Engine (docu.js + build_d2.js):
- 2.5D parallax: depth maps from Depth-Anything-V2-Small (`depth.py`), 3 depth layers per photo
- ink map with Bellandur at (0,0), approximate km positions
- timeline ribbon at the top
- zoom-through / dip / white transitions
- era grade: black-and-white → sepia → colour → dark

Build: `cat head.html docu.js build_d2.js tail > stage.html`

Sources:
- Scroll / PTI, 19 Jan 2018: Army called in
- Down To Earth: 2015–17 fires
- IISc: Bellandur foam research (surfactants, industrial hydrocarbons)
- IISc ETR: Koramangala–Challaghatta (K&C) valley
- Citizen Matters
- Flipkart Stories
- The News Minute

Fire footage is stock (Mixkit) and is tagged "illustrative" on screen.
