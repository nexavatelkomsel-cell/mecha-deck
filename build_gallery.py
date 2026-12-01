"""Generate the public offline catalog from fictional catalog.json markup."""
from pathlib import Path
from html import escape
from variants import ROWS, SHELL_BG
ROOT = Path(__file__).resolve().parent
USAGE = dict(zip(
    ['C01','C02','C03','C03-transition','C04','C05','C06','C07','C08','C09','C10','C11','C12','C13','C14','C15','C16','C17','C18','C19','C20','C21','C22','C23','C24','C25','C26','C27','C28','X01','X02'],
    ['Open a deck; choose a premium variant for a visual-first introduction.',
     'Close with a summary or next action.', 'Separate chapters with an agenda.',
     'Pause for one important statement.', 'Start custom content; background variants preserve the shell.',
     'Explain team ownership without personal data.', 'Highlight a small set of headline metrics.',
     'Compare short ideas with equal visual weight.', 'Present a portfolio or program ledger.',
     'Explain features with compact icon-led descriptions.', 'Pair observations with lessons.',
     'Emphasize a takeaway or outcome.', 'Compare records with consistent columns.',
     'Show milestones; vertical variant suits a sequential narrative.', 'Summarize four planning periods.',
     'Show illustrative task durations; replace both labels and grid spans with your schedule.',
     'Compare magnitudes; edit SVG geometry alongside values.', 'Rank categories by magnitude.',
     'Show a trend; edit points and labels together.', 'Compare shares that total 100 percent.',
     'Explain audience groups or a funnel.', 'Compare two states using the same criteria.',
     'Explain a sequence with illustrative screen placeholders.', 'Show workflow states and progress.',
     'Connect strategic pillars to an ambition.', 'Expand one topic into structured detail.',
     'Explain branching decisions and recovery paths.', 'Sketch interface concepts, not production screenshots.',
     'Explain rules and signal routing.', 'Show a part-to-whole relationship; update all geometry and labels.',
     'Document empty, loading, missing-asset or error states.']))

def page(rows, title, rel=''):
    styles = ''.join(f'<link rel="stylesheet" href="{rel}styles/{c}.css">' for c in ['kit','gallery','cover-variants','variants','shell-bg'])
    nav = ''.join(f'<li><a href="#{r["id"]}"><code>{r["id"]}</code>{escape(r["title"])}</a></li>' for r in rows)
    sections = ''.join(f'<section class="g-item" id="{r["id"]}" data-family="{r["family"]}"><h2><code>{r["id"]}</code>{escape(r["title"])}</h2><p class="g-meta">Fictional example · editable HTML/CSS/SVG</p><div class="stage">{r["article"].replace("src=\"assets/", "src=\""+rel+"assets/")}</div></section>' for r in rows)
    return f'<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{title}</title>{styles}<script defer src="{rel}assets/scale.js"></script></head><body><a class="skip" href="#gallery">Skip navigation</a><header class="g-head"><h1>{title}</h1><p>31 layout families · 70 previews · fictional examples only. All imagery is original geometric SVG. Slide canvas 960×540.</p><p><a href="{rel}index.html">Gallery</a> · <a href="{rel}cover-variants.html">Premium covers</a></p></header><div class="g-wrap"><nav class="g-nav" aria-label="Layouts"><h2>Layouts</h2><ol>{nav}</ol></nav><main class="g-main" id="gallery">{sections}</main></div></body></html>'

def main():
    from deck import backup
    for name in ['index.html', 'templates/components.html', 'cover-variants.html', 'docs/templates.md']:
        path = ROOT/name
        if path.exists(): backup(path)
    (ROOT/'index.html').write_text(page(ROWS, 'MechaDeck · Layout gallery'))
    (ROOT/'templates').mkdir(exist_ok=True)
    (ROOT/'templates/components.html').write_text(page(ROWS, 'MechaDeck · Reusable layouts', '../'))
    covers = [r for r in ROWS if r['id'] in ['C01-v2','C01-v3','C01-v4','C01-v5']]
    (ROOT/'cover-variants.html').write_text(page(covers, 'MechaDeck · Premium covers'))
    (ROOT/'docs').mkdir(exist_ok=True)
    assert set(USAGE) == {r['family'] for r in ROWS}
    (ROOT/'docs/templates.md').write_text('# MechaDeck templates\n\nGenerated from catalog.json by build_gallery.py; do not edit this table directly. All preview content and schedules are fictional.\n\n'+f'{len(USAGE)} families · {len(ROWS)} previews · {len(covers)} premium covers · {len(SHELL_BG)} alternative backgrounds.\n\n'+'| Family | Template ID | Layout | When to use |\n|---|---|---|---|\n'+''.join(f'| {r["family"]} | `{r["id"]}` | {r["title"]} | {USAGE[r["family"]]} |\n' for r in ROWS)+'\n## Background modifiers\n\nUse `python deck.py --deck demo.html bg all KIND` (or a 1-based slide number instead of `all`). These change decoration, not content.\n\n| KIND | Appearance | When to use |\n|---|---|---|\n| default | Plain content shell | Dense tables or charts; maximum contrast |\n'+''.join(f'| {key} | {label} | {usage} |\n' for key,label,usage in SHELL_BG)+'\n`photo` is a compatibility name: it uses an original geometric SVG, not a stock photo. Background previews C04-v3 through C04-v7 demonstrate mesh, contour, grid, band and photo respectively.\n\nVariants change layout, not just decoration. `variant` replaces slide content: back up first. Chart labels are not data-bound; editing text alone does not update shapes. Update geometry and accessible descriptions too. See [commands](commands.md), [installation](installation.md) and [README](../README.md).\n')
    print(f'PASS: {len(set(r["family"] for r in ROWS))} families; {len(ROWS)} previews; {len(covers)} premium covers; {len(SHELL_BG)} background alternatives')
if __name__ == '__main__':
    main()
