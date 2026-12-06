# Changelog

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
