# Decision queue

Runs add questions here instead of guessing. Myk answers inline, under **Answer:**, from his phone (GitHub app or web), or tells Claude in chat. A run reads this file first and acts on any new answers.

Format: ID, the question, why it matters, options with a recommendation, what is blocked.

---

## D1 — Where should the installable/offline build live? (OPEN)
Service workers are refused inside claude.ai artifacts, so a real "install to home screen, works offline" build needs another host.
- **(a) GitHub Pages from a public repo (recommended).** Free and simple. The game is already public, so you lose little by publishing its source. Each run would deploy to `https://xxxxmickxxxx-beep.github.io/honk-pond/`.
- (b) GitHub Pages from this private repo. Requires a paid GitHub plan.
- (c) Keep the artifact only and skip true install. B1–B3 still happen, so a later switch is cheap.
Blocks: B4.
**Answer:**

## D2 — Real-device frame rate (OPEN, needs Myk with his phone)
The harness is relative. After A1 ships to the dev copy, play Home Pond for a minute in Challenge mode and say: smooth / slight stutter / choppy, and whether the phone gets warm. That decides whether A7 is needed.
**Answer:**

## D3 — Harness font-error filter (FYI, not blocking)
On 2026-12-05 the unattended run found that `tools/check.py` failed `no_js_errors` on unchanged code. The cause was that the sandbox can't reach fonts.googleapis.com, and the existing `'fonts.g'` exclusion only checked the message text. The run widened the filter to also check the console message's location URL. That matches the filter's evident intent, and no other errors are ignored. B1 (self-hosted font) will remove the dependency entirely.
- (a) Keep the fix (recommended).
- (b) Revert it and treat font-load failures as real failures.
Blocks: nothing.
**Answer:**
