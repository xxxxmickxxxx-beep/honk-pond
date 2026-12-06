# Runbook for unattended runs

You are a fresh session with no memory of earlier runs. This file plus SPEC.md, BACKLOG.md and DECISIONS.md are the whole context. Read all four before you change anything.

## Fixed IDs
- Dev artifact (publish here): `f7ebccf3-a755-421c-bd05-669bdd7a9280`. It is private (`read: owner`).
- Live artifact: `47c24181-9be9-4018-b5cc-a43923de064f`. **Never publish to it, edit it or copy into it.** Only Myk promotes to live, by asking Claude in chat.
- Repo: `xxxxmickxxxx-beep/honk-pond`, branch `main`.

## Each run
1. Clone the repo, using the session's add_repo flow if needed. Run `pip install playwright --break-system-packages && python3 -m playwright install chromium` if `tools/check.py` can't start.
2. Read DECISIONS.md. Apply any newly answered decisions: unblock items and note it in CHANGELOG.
3. Pick the **first unchecked, unblocked** item in BACKLOG.md. Do exactly one item. If it's too large for one run, split it in BACKLOG.md and do the first part.
4. Implement it. Stay within SPEC.md's locked decisions. If you hit a real design choice the spec doesn't settle, don't guess: add a D-entry to DECISIONS.md with a recommendation, then pick the conservative option or skip the item.
5. Verify with `python3 tools/check.py index.html --json /tmp/after.json`. It must PASS, and no perf scene may regress more than 5% against `tools/baseline.json`. If it fails and you can't fix it within the run, discard your code changes (`git checkout -- .`), log the failure in CHANGELOG and DECISIONS, and stop.
6. If perf improved, copy the new numbers into `tools/baseline.json`.
7. Check the item off, add a CHANGELOG entry (date, what changed, before/after fps per scene, anything Myk should try on his phone), and commit with a clear message. Push to `main`.
8. Publish to the dev artifact: first `list_files` on it, then `publish_files` with every served file (`index.html`, plus any manifest, icons, sw or fonts) and a version label matching the backlog ID. If the artifact tools (`mcp__claude-artifacts__*`) aren't available in this session, even after a ToolSearch, skip publishing. The pushed commit is the deliverable. Add `UNPUBLISHED: <commit sha>` to the CHANGELOG entry and say "not published to dev copy" in the notification.
9. Finish with a push notification, and with SendUserMessage if available, in under 60 words: what changed, the fps delta, and any open decision IDs. No recap of steps.

## Never
- Publish to, or touch, the live artifact.
- Change art direction, gameplay tuning or localStorage keys (SPEC.md).
- Do more than one backlog item per run, or start Track B items before Track A, unless Track A is fully blocked.
- Force-push, rewrite history or delete files you didn't create this run.
