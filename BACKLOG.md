# Backlog

One item per run, taken top-down. Skip an item marked **BLOCKED** until its decision in DECISIONS.md is answered. Move finished items to CHANGELOG.md with the run date and before/after perf numbers.

Every item must pass `tools/check.py` (PASS, no new JS errors) and must not regress any perf scene by more than 5% against the current `tools/baseline.json`. After an item that improves perf, refresh the baseline.

## Track A: Android polish and speed

- [x] **A1 Render-resolution cap.** (done 2026-12-05, see CHANGELOG) Render the canvas at min(devicePixelRatio, 2) by default. Add an adaptive step that drops to 1.5, then 1.25, if the smoothed frame time stays above ~20 ms for 2 s on a real device, and steps back up when there's headroom. Keep `resize()` scenery rebuilds tied to the chosen scale. Expect the biggest single win, since the game is fill-bound. Add the current render scale to `__honk.state`.
- [ ] **A2 Cache per-frame gradients** **BLOCKED on D5** (2026-12-07: A2a retried under the D4 gate and discarded; recommendation is to drop A2a and do A2b). Split: A2a = full-screen work (tint + vignette, sky, fireflies), A2b = bird, water, sun/moon and prop gradients. A2a was tried on 2026-12-05 and discarded; findings are in CHANGELOG and D4. Original scope: Goose body gradients, pond water gradient, sky gradient, vignette and firefly radial gradients are created every frame. Pre-render them into offscreen canvases or cache them keyed by palette step. The vignette and time tint can be one cached overlay that is redrawn only when the palette changes noticeably.
- [ ] **A3 Static water layer.** Pre-render water base, tree reflection and lily pads into an offscreen layer, rebuilt on resize or on palette change at most every 0.5 s of game time. Draw shimmer, glitter and ripples live on top.
- [ ] **A4 Frame pacing and battery.** Stop the rAF loop's heavy work when paused or hidden, keeping a cheap idle. Lower title-screen idle cost: cap it at 30 fps or render fewer ambient effects.
- [ ] **A5 Touch feel.** Measure the delay from pointerdown to the corn throw. Make sure there's no 300 ms delay and no accidental double toss. Check that a multi-touch from a child doesn't spam tosses beyond the bag, and that palm rejection doesn't fire taps on the HUD. Use the `__honk.tap` path in the harness, and add a test for rapid taps.
- [ ] **A6 iPhone pass.** Use static review, since there's no device. Check: audio unlock on first touch; `100vh`/safe-area handling with the Safari toolbar; no `requestFullscreen` assumption; `orientation.lock` failing quietly; `-webkit-` fallbacks. List anything that needs Myk to test in DECISIONS.md as a question rather than guessing.
- [x] **A7 Low-end quality tier.** Not needed: D2 answered 2026-12-07, no slowdowns on Myk's phone. If A1 alone is not enough on Myk's phone (see D2), reduce blade count, reed count and particle caps behind a quality flag. Don't touch bird count.

## Track B: Installable and offline

- [ ] **B1 Self-host the font.** Ship Baloo 2 (weights 500/700/800, latin) as woff2 files, from the npm package `@fontsource/baloo-2`, referenced relatively. Keep Google Fonts as a fallback in the stack. The game must render correctly with no network.
- [ ] **B2 Manifest and icons.** Add `manifest.webmanifest` (name, short_name "Honk Pond", portrait, theme `#2f5d3a`, standalone) and procedurally drawn PNG icons at 192, 512 and maskable 512 sizes, rendered from a goose head drawn with the game's own drawing code via a script in `tools/`. Link it from `index.html`. It does nothing on the artifact host and is harmless there.
- [ ] **B3 Service worker.** Add `sw.js` with cache-first for the app shell (index, fonts, icons, manifest) and versioned cache names. Register it only when `'serviceWorker' in navigator`, the page is not in a sandboxed frame, and it's not on claude.ai. Wrap everything in try/catch so the artifact build is unaffected.
- [ ] **B4 Deploy the installable build to GitHub Pages** (D1 answered (a)). Needs the repo made public: confirm with Myk before changing visibility.
- [ ] **B5 Install prompt UX.** On the title card, add a small "Add to home screen" button that shows only when `beforeinstallprompt` fired (Android). On iOS standalone-capable Safari, show a one-line hint. Don't nag: show it once and remember with localStorage.
