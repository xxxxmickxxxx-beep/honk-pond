# Changelog

## 2026-12-21 — Koi eat the corn; decoration pass (branch `koi-and-decor`, not on main)
- Koi Garden: the 7 koi are now real swimmers instead of a fixed loop. They wander, notice corn floating in the pond, race over (two at most per kernel), and come up with an open mouth to gulp it, with a ripple and a plop. First time per round: "The koi love corn!".
- Birds come first: koi only take corn that no bird has picked as its target. In Challenge they also wait until corn has floated 3 s (0.6 s in Free play), and after eating they rest 5–9 s (2.5–5 s in Free play). Corn older than 9 s is left for the turtle. Scoring and the bird book are unchanged; koi give no points.
- Harness check (Node canvas, not a browser): 8 Koi Garden Challenge rounds with a scripted player each way, mean survival 173 s with koi vs 165 s without (noise), birds fed 256 vs 240. Free play, 10 game-minutes: koi took about a quarter of the corn; birds were fed about as often as on other ponds.
- Koi Garden: the red bridge used to sit on plain grass at the far shore. It now crosses a little stream that runs out of the trees into the pond (placed where the far shore is flattest; water colour follows the time of day).
- Koi Garden: stepping stones now start at the shore and stop above the corn bag bar instead of running under it.
- Tropical Lagoon: the foreground palm is smaller and lower, so its fronds stay over the sand and no longer hide birds swimming near the shore.
- All ponds: reed clumps no longer get cut in half at the screen edge; Winter ice floes stay fully on screen; ground props are kept clear of the corn bag bar.
- Free play only: corn refills twice as fast, 7.2 kernels a second instead of 3.6 (an empty 30-kernel bag is full again in about 4 s instead of 8). Challenge refill is unchanged. Myk's request, 2026-12-22.
- `__honk` extended: `koi`.
- `tools/check.py` not run (no browser here; D5 still open).

## 2026-12-12 — Bird book, 13 new birds, 3 new ponds (branch `expansion`, not on main)
- Bird book: 28 pages, each with a portrait drawn by the game's own bird drawers, a true fact, where it lives, and how often it was fed. Unfound birds show as silhouettes. 14 stickers (gentle achievements). Saved in localStorage key `honkpond-book` (new; old keys untouched). Erasing the book takes a 2-second hold.
- New birds: flamingo, white ibis, roseate spoonbill, whistling duck, Egyptian goose, white pelican, mandarin, black swan, common loon, harlequin duck, hooded merganser, barnacle goose, and the whooping crane (legendary). Each has its own call. Loons and mergansers dive and pop up somewhere else.
- Rare visitors: every pond has a `rares` table; about 1 flock in 15 is rolled from it. Rare and legendary arrivals get a gold announcement and sparkles.
- New ponds: Tropical Lagoon (5 birds found), Koi Garden (9), Mountain Lake (13). Locked ponds can always be visited in Free play; Play (challenge) opens once the book has enough birds.
- End card lists new birds, stickers and unlocked ponds for the round. Bird book is reachable from the title, pause and end screens.
- `__honk` extended: `book`, `bookShow`, `openBook`, `resetBook`, `logBird`, `setMap`, `buildMaps`, `portrait`.
- Checked with a Node canvas harness only (no browser here): zero JS errors across all 7 ponds, Free play ran 40 game-minutes with no bites, Challenge reaches sunset, book survives a reload. `tools/check.py` and the perf gate were not run (D5 is still open, and Playwright's browser download is blocked here).

## 2026-12-07 (run 2) — A2a retried, discarded (no game change)
- Retried A2a option 3 under the D4 harness. Before touching code, the unchanged build measured title 12.7, home 7.9, winter 7.1, city 7.9, marsh 7.2 fps (baseline 11.6 / 8.5 / 8.0 / 8.4 / 7.4). It is already below the 5% gate on home and winter.
- Merged tint + vignette, exact version (7 stops; max 3/255 difference from the current look): PASS on smoke checks, but perf was title 8.6, home 6.7, winter 7.2, city 6.7, marsh 6.3 (−26%/−21%/−10%/−20%/−15% vs baseline). Measured side by side with the old build, the title screen was consistently ~20% slower: many-stop gradients lose Chromium's fast path.
- 2-stop merged version: neutral on the title screen, but colours drift by up to 14/255 at the screen edges. That's an art change, so it wasn't shipped.
- Firefly glow sprite alone (original tint + vignette kept): title 11.5, home 7.7, winter 8.0, city 7.9, marsh 6.6 (−1%/−9%/0%/−6%/−11%). **FAIL**. The busy scenes are daytime, so the firefly code doesn't even run there; this is machine noise. A side-by-side night test was within noise.
- Code reverted per the runbook. `baseline.json` is unchanged. Nothing was published to the dev copy (no game change). A2 is BLOCKED on new decision D5 (fix the gate: same-session A/B; and drop A2a).

## 2026-12-07 — Decisions answered and applied (no game change)
- D1 (a): GitHub Pages from a public repo. B4 unblocked, with a confirm-before-going-public note.
- D2: no slowdowns on Myk's phone. A7 dropped.
- D3 (a): kept the font-error filter fix.
- D4 (a): `tools/check.py` now pins the render scale at the cap for the perf scenes and reports the median of 3 measurement windows per scene. It also has a separate `adaptive` section, not gated, that lets adaptive scaling run on a busy Home Pond and records where it settles (1.25 under 4× throttle). Two runs now agree within about 10%; before, swings reached 30%. `tools/baseline.json` is refreshed (average of the 2 runs): title 11.6, home 8.5, winter 8.0, city 8.4, marsh 7.4 fps. These are lower than the old baseline because the scale is now fixed at 2× instead of dropping to 1.25×; that's expected, not a regression.
- A2 unblocked.

## 2026-12-05 (run 2) — A2a attempted, discarded (no code change shipped)
- Split A2 into A2a (full-screen gradient work) and A2b (bird, water, sun/moon and prop gradients). Tried A2a three ways:
  1. A cached low-res tint + vignette overlay and a cached sky strip, stretched to the screen. **Slower.** Busy scenes were about 10% down against the previous build: stretched drawImage costs more than the gradients it replaced.
  2. A cached overlay at exactly the canvas resolution (1:1 blit). Still 7–18% down. A full-screen texture blit costs more than the gradient shader in headless Chromium's GPU path.
  3. Tint and vignette merged into one radial gradient (exact in premultiplied colour), plus a pre-rendered firefly glow sprite. With the render scale pinned for a fair comparison, this was within noise of the previous build (±10% run to run). No measurable gain.
- Gate result for option 3 against `tools/baseline.json` (median of 3 runs): title +2%, home −29%, winter −2%, city +11%, marsh −6%. **FAIL** on home and marsh. The unchanged previous build also fails on home: −18% (median 16.7 against 20.3). So the gate is currently measuring noise and adaptive-scaling timing, not this change. See D4.
- Code reverted per the runbook. `baseline.json` is unchanged. A2 is marked BLOCKED on D4.

## 2026-12-05 — A1 render-resolution cap
- Main canvas now renders at min(devicePixelRatio, 2) instead of up to 2.5. Scenery layers are built at that cap too.
- Adaptive step: if the smoothed frame time stays above 20 ms for 2 s, render scale drops 2 → 1.5 → 1.25. It steps back up after 5 s steady at vsync (< 17.5 ms). If it bounces back down within 15 s, the wait before the next step-up doubles, up to 120 s. Frames over 250 ms and hidden-tab time are ignored. Scale changes only resize the main canvas; scenery isn't rebuilt (no reshuffled reeds mid-game). Gameplay is unchanged (still `dt`-based).
- `__honk.state.rs` gives the current render scale. `__honk.render` gives {rs, levels, auto, ftAvg}. `__honk.setAdaptive(false)` pins the scale to the cap.
- Harness fix: `tools/check.py` ignored Google Fonts errors only when the URL was in the message text. Chromium puts it in `location`, so a blocked fonts request failed `no_js_errors` on untouched code in this sandbox. The filter now checks the location URL as well. See D3.
- fps (4× throttle, DPR 2.625). This run's machine was slower than the one that made the old baseline; "before" is the untouched code on this machine.

  | scene | old baseline | before (this box) | cap only | shipped (cap + adaptive) |
  |---|---|---|---|---|
  | title | 8.5 | 5.9 | 11.2 | 13.8 |
  | home busy | 7.8 | 6.1 | 7.0 | 20.3 |
  | winter busy | 7.9 | 5.9 | 7.9 | 16.9 |
  | city busy | 7.9 | 6.0 | 8.3 | 17.4 |
  | marsh busy | 7.1 | 5.1 | 8.3 | 15.8 |
- `tools/baseline.json` is refreshed with the shipped numbers. In the harness, adaptive drops to 1.25 within about 4 s, so later baselines measure that scale.
- On the phone: play Home Pond in Challenge for a minute (D2). Check that it still looks crisp. If it looks soft, adaptive has stepped down, which tells us the phone was below about 50 fps. Battery saver can cap Chrome at 30 fps, which would also trigger the step-down.

## 2026-12-05 — repo created
- Imported the live game (artifact version 1795846295-ad0e, sha256 510c8d11…).
- Added `tools/check.py` (smoke checks and phone-emulated perf) and `tools/baseline.json`.
- Baseline at 4× throttle and DPR 2.625: title 8.5 fps, busy maps 7.1–7.9 fps. At DPR 1: 30–49 fps. The game is fill-bound.
