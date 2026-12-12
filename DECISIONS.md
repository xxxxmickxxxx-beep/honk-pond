# Decision queue

Runs add questions here instead of guessing. Myk answers inline, under **Answer:**, from his phone (GitHub app or web), or tells Claude in chat. A run reads this file first and acts on any new answers.

Format: ID, the question, why it matters, options with a recommendation, what is blocked.

---

## D1 — Where should the installable/offline build live? (ANSWERED)
Service workers are refused inside claude.ai artifacts, so a real "install to home screen, works offline" build needs another host.
- **(a) GitHub Pages from a public repo (recommended).** Free and simple. The game is already public, so you lose little by publishing its source. Each run would deploy to `https://xxxxmickxxxx-beep.github.io/honk-pond/`.
- (b) GitHub Pages from this private repo. Requires a paid GitHub plan.
- (c) Keep the artifact only and skip true install. B1–B3 still happen, so a later switch is cheap.
Blocks: B4.
**Answer:** (a) GitHub Pages from a public repo — Myk, 2026-12-07. Note for the B4 run: this needs the repo switched to public. That changes who can see the repo, so confirm with Myk in chat before flipping it, unless he has already said to.

## D2 — Real-device frame rate (ANSWERED)
The harness is relative. After A1 ships to the dev copy, play Home Pond for a minute in Challenge mode and say: smooth / slight stutter / choppy, and whether the phone gets warm. That decides whether A7 is needed.
**Answer:** Myk, 2026-12-07: fairly high-end phone, no slowdowns noticed. A7 not needed.

## D3 — Harness font-error filter (ANSWERED)
On 2026-12-05 the unattended run found that `tools/check.py` failed `no_js_errors` on unchanged code. The cause was that the sandbox can't reach fonts.googleapis.com, and the existing `'fonts.g'` exclusion only checked the message text. The run widened the filter to also check the console message's location URL. That matches the filter's evident intent, and no other errors are ignored. B1 (self-hosted font) will remove the dependency entirely.
- (a) Keep the fix (recommended).
- (b) Revert it and treat font-load failures as real failures.
Blocks: nothing.
**Answer:** (a) keep the fix — Myk, 2026-12-07.

## D4 — The perf gate is unreliable since A1 (ANSWERED)
Found 2026-12-05, run 2. Since A1, `check.py` measures with adaptive render scaling on, and the scale steps down at different moments in each run. The busy-scene fps therefore depends on when the step-downs happened. Run-to-run noise on this machine is ±10–15% anyway, and the gate allows 5%. The unchanged A1 build now measures 18% below `baseline.json` on Home Pond, so every perf item will fail the gate whatever it does.
- **(a) Recommended:** change `check.py` to call `__honk.setAdaptive(false)` (fixed scale at the cap) for the perf scenes, measure each scene 3 times and take the median, then re-baseline. Optionally add one separate scene that reports the adaptive scale reached, without gating on it.
- (b) Keep the harness as is, and widen the regression threshold to 15%.
- (c) Keep both as they are. Perf items stay blocked.
Also about A2a: option 3 (tint + vignette as one gradient, plus a cached firefly sprite) was neutral in the harness. It's still plausibly a small win on a real GPU, since it saves one full-screen pass and makes 14 fewer gradient objects at night. Should a run ship it after D4 if it passes the fixed gate, or drop A2a and move on to A3?
Blocks: A2 (and in practice A3, A4 and A7, which are gated on the same numbers).
**Answer:** (a) — Myk, 2026-12-07. Applied the same day: perf scenes pin the scale and take the median of 3 windows, and the baseline is refreshed. A2a option 3 isn't decided; the next run can retry A2 under the fixed gate and ship whatever passes.

## D5 — The perf gate still fails on unchanged code (OPEN)
Found 2026-12-07 (A2a retry). With D4's fixed harness, the untouched build measured below `tools/baseline.json` on two separate runs today: home 7.9 and 6.4 fps (baseline 8.5, −7% and −25%), winter 7.1 and 6.9 (baseline 8.0, −11% and −14%). The stored baseline was taken on a different machine/session, and this machine's speed drifts between runs. A 5% gate against a stored number can't be passed reliably by anything, including non-perf items like A5/A6.
- **(a) Recommended:** change `check.py` to A/B in one session: measure `git show HEAD:index.html` and the working copy alternately (e.g. 3 rounds each) in the same browser, and gate on the median ratio (new/old ≥ 0.95). `baseline.json` becomes a record only. Also add a night scene so night-only effects (fireflies, moon) get measured: today's busy scenes are all daytime.
- (b) Widen the threshold against `baseline.json` to 20%. Simple, but it would miss real regressions of 10–15%.
- (c) Keep as is. Every item stays blocked in practice.
Also, A2a: recommend **dropping it** and moving to A2b/A3. Findings today: the exact merged tint+vignette (7 stops) is ~20% *slower* on the title screen than the current code measured side by side; a 2-stop merge is neutral but shifts colours by up to 14/255 at the edges (an art change, so not shipped); the firefly sprite alone is neutral at night and isn't exercised by the gate.
Blocks: A2 (and in practice every item, because all of them must pass the gate).
**Answer:**


## D6 — Expansion design calls (OPEN, 2026-12-12)
Made provisionally so the work could go ahead; any can be changed.
- Pond unlocks gate only Challenge. Free play can visit every pond from the start, so a toddler is never blocked.
- Rare roll is 1 in 15 flocks. A 40-minute Free play session on Mountain Lake showed about 2 whooping crane flocks; the legendary may want to be rarer.
- The Lagoon has fewer Canada geese, so Challenge there is gentler than at Home Pond. Unlock order roughly tracks difficulty, but nothing tunes it.
- Feed types (corn, peas, bread) are NOT built. Open question for Myk: worth it, or does it clutter a one-tap game for a small child?
- A book page is recorded on first feed (heron on a fish catch, turtle on a corn snap, bully on feed or shoo).
