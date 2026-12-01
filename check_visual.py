"""Narrow rendered regression: no thin full-height left-edge slide stripe.
Not a beauty test. Requires the same installed Playwright/Chromium as check_runtime.py.
"""
from pathlib import Path
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent
JS = """() => [...document.querySelectorAll('.slide')].flatMap((slide, i) => {
  const bounds = slide.getBoundingClientRect(), scale = bounds.width / 960, found = [];
  for (const el of [slide, ...slide.querySelectorAll('*')]) {
    const r = el.getBoundingClientRect(), css = getComputedStyle(el);
    if (css.display === 'none' || css.visibility === 'hidden') continue;
    const thin = w => w > 0 && w <= 24 * scale;
    const full = h => h >= bounds.height - scale;
    const left = Math.abs(r.left - bounds.left) <= scale;
    const top = Math.abs(r.top - bounds.top) <= scale;
    if (left && top && full(r.height) && thin(r.width)) found.push([i + 1, el.className]);
    if (left && top && full(r.height) && parseFloat(css.borderLeftWidth) > 0 && parseFloat(css.borderLeftWidth) <= 24)
      found.push([i + 1, 'slide-edge border']);
    for (const pseudo of ['::before', '::after']) {
      const s = getComputedStyle(el, pseudo);
      if (s.content === 'none' || s.display === 'none' || s.position !== 'absolute') continue;
      if (el === slide && parseFloat(s.left) === 0 && parseFloat(s.top) === 0 &&
          parseFloat(s.width) > 0 && parseFloat(s.width) <= 24 && parseFloat(s.height) >= 539)
        found.push([i + 1, pseudo]);
    }
  }
  return found;
})"""

def main():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page(viewport={'width': 1440, 'height': 1000})
        for name in ['index.html', 'templates/components.html', 'cover-variants.html', 'example-deck.html']:
            page.goto((ROOT / name).as_uri())
            page.wait_for_load_state('load')
            assert page.locator('.slide').count(), name
            assert not (issues := page.evaluate(JS)), (name, issues)
        # Prove the detector catches the removed 12/1600-width stripe at kit scale.
        page.evaluate("document.querySelector('.slide').insertAdjacentHTML('beforeend', '<i style=\"position:absolute;left:0;top:0;width:7.2px;height:540px;background:#0b59c8\"></i>')")
        assert page.evaluate(JS), 'Regression detector did not catch injected stripe'
        browser.close()
    print('PASS: rendered left-edge stripe regression; injected stripe detected. Not a beauty test.')

if __name__ == '__main__':
    main()
