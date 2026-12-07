"""Smoke test + perf benchmark for Honk Pond.
Usage: python3 tools/check.py [path/to/index.html] [--json out.json]
Emulates a mid-range Android phone (412x915 @ DPR 2.625, 4x CPU throttle).
Exit code 1 if any smoke check fails.
Perf scenes run with adaptive render scaling OFF (fixed at the cap) and report the median of 3 windows (D4).
The 'adaptive' section is informational only and is not part of the regression gate."""
import sys, json, pathlib, statistics
from playwright.sync_api import sync_playwright

args = [a for a in sys.argv[1:] if not a.startswith('--')]
page_path = pathlib.Path(args[0] if args else 'index.html').resolve()
out = sys.argv[sys.argv.index('--json') + 1] if '--json' in sys.argv else None
res = {'errors': [], 'smoke': {}, 'perf': {}}

FRAMES_JS = """(ms) => new Promise(r => { const t = []; let last = performance.now(); const end = last + ms;
  function f(now) { t.push(now - last); last = now; if (now < end) requestAnimationFrame(f); else r(t); } requestAnimationFrame(f); })"""

def median_stats(ms, n=3):
    runs = sorted((stats(pg.evaluate(FRAMES_JS, ms)) for _ in range(n)), key=lambda r: r['fps'])
    return runs[n // 2]

def stats(t):
    t = sorted(t[2:]) or [0]
    return {'frames': len(t), 'avg_ms': round(statistics.mean(t), 2), 'p95_ms': round(t[int(len(t) * .95) - 1], 2),
            'fps': round(1000 / statistics.mean(t), 1), 'over_33ms': sum(1 for x in t if x > 33.4)}

with sync_playwright() as p:
    b = p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required'])
    ctx = b.new_context(viewport={'width': 412, 'height': 915}, device_scale_factor=2.625, is_mobile=True, has_touch=True)
    pg = ctx.new_page()
    pg.on('pageerror', lambda e: res['errors'].append(str(e)))
    pg.on('console', lambda m: m.type == 'error' and 'fonts.g' not in m.text + (m.location or {}).get('url', '') and res['errors'].append(m.text))
    pg.goto(page_path.as_uri()); pg.wait_for_timeout(1500)
    pg.evaluate("window.__honk.setAdaptive(false)")
    cdp = ctx.new_cdp_session(pg); cdp.send('Emulation.setCPUThrottlingRate', {'rate': 4})
    res['perf']['title_screen'] = median_stats(4000)
    for m in ['home', 'winter', 'city', 'marsh']:
        pg.evaluate(f"document.querySelector('.map[data-m={m}]').click()")
        pg.evaluate("window.__honk.start('challenge')")
        pg.evaluate("window.__honk.skip(60)")
        for _ in range(10): pg.evaluate("window.__honk.tap(206 + (Math.random()-.5)*200, 500 + (Math.random()-.5)*200)")
        res['perf'][m + '_busy'] = median_stats(5000)
        st = pg.evaluate("window.__honk.state")
        res['smoke'][m + '_running'] = st['running'] or st['hearts'] <= 0
        res['smoke'][m + '_has_birds'] = pg.evaluate("window.__honk.geese.length") > 0
    # informational: let adaptive scaling run on a busy Home Pond and report where it settles
    pg.evaluate("document.querySelector('.map[data-m=home]').click()"); pg.evaluate("window.__honk.start('challenge')"); pg.evaluate("window.__honk.skip(60)")
    pg.evaluate("window.__honk.setAdaptive(true)")
    a = stats(pg.evaluate(FRAMES_JS, 8000)); a['settled_rs'] = pg.evaluate("window.__honk.state.rs"); res['adaptive'] = {'home_busy': a}
    pg.evaluate("window.__honk.setAdaptive(false)")
    pg.evaluate("window.__honk.start('free')"); pg.evaluate("window.__honk.skip(300)")
    st = pg.evaluate("window.__honk.state")
    res['smoke']['free_never_ends'] = st['running'] and st['hearts'] == 3
    pg.evaluate("window.__honk.start('challenge')"); pg.evaluate("window.__honk.skip(185)")
    res['smoke']['challenge_ends_at_sunset'] = not pg.evaluate("window.__honk.state")['running']
    cdp.send('Emulation.setCPUThrottlingRate', {'rate': 1})
    pg.screenshot(path=str(page_path.parent / 'tools' / 'last-run.png'))
    b.close()

res['smoke']['no_js_errors'] = not res['errors']
ok = all(res['smoke'].values())
print(json.dumps(res, indent=1)); print('PASS' if ok else 'FAIL')
if out: pathlib.Path(out).write_text(json.dumps(res, indent=1))
sys.exit(0 if ok else 1)
