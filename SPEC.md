# Honk Pond — spec

A single-file canvas game (`index.html`). You toss corn to feed Canada geese and other birds at a pond. In Challenge mode you survive until sunset and starving geese bite. Free play is a no-fail mode for small children with an endless day/night cycle. It has four maps (Home, Winter, City Park, Autumn Marsh), about ten species, and rare goose variants.

## Who plays it, on what
- **Primary:** Myk's Android phone (Chrome). **Secondary:** partner's iPhone (Safari).
- Small children play Free play. The kid-lock behaviour is a hard requirement: the menu needs a 1.5 s hold, there's a pin/Guided Access tips panel, and nobody gets bitten.

## Locked decisions (do not revisit without a DECISIONS.md entry)
1. One `index.html` holds the game logic. Extra files (manifest, icons, service worker, fonts) are allowed. The game must still run when `index.html` is opened on its own.
2. Everything is drawn procedurally on canvas. No image assets for birds or scenery.
3. Look and feel stay as they are: Baloo 2, the cream HUD chips, picture-book painted style. Polish work must not change the art direction.
4. Gameplay tuning stays as it is (spawn rates, hunger, bag, day length, scoring). Performance work must not change how the game plays at a given frame rate. Simulation stays `dt`-based.
5. `window.__honk` is the test hook. Keep it working, and extend it rather than break it.
6. localStorage keys `honkpond-map`, `honkpond-best`, `honkpond-best-<map>` stay compatible, so players keep their bests.

## Hosting facts (verified 2026-12-05)
- Live game: artifact `47c24181-9be9-4018-b5cc-a43923de064f`, **public**. Unattended runs never publish here.
- Dev copy: a private artifact whose slug is recorded in RUNBOOK.md. Every run publishes here.
- The artifact host runs pages in a sandboxed frame. There, **service workers are refused** and outside fetches are blocked, apart from Google Fonts and a few CDNs. A real installable/offline build therefore needs a different host. See DECISIONS.md D1.

## How performance is measured
`python3 tools/check.py index.html --json out.json` runs headless Chromium. It emulates a 412×915 phone at DPR 2.625 with a 4× CPU throttle, runs smoke checks, and measures frame times on the title screen plus a busy scene on each map.

Headless rendering is software-only, so absolute fps is far worse than a real phone. **Use the numbers as a relative yardstick only:** compare against `tools/baseline.json`, never against 60.

Baseline finding: at DPR 1 the same scenes run about 4× faster (8 fps becomes 30–49 fps). The game is **fill-rate bound**, and full-DPR canvas plus per-frame gradients and full-screen overlays dominate the cost.
