# CLI reference

Run from the kit with its Python environment activated. `python deck.py --help` and each subcommand's `--help` are authoritative. Global option `--deck PATH` must appear **before** the command. Default deck: kit-root `example-deck.html`. All positions and selector indices start at 1.

| Command | Syntax | Behavior |
|---|---|---|
| new | `new OUT [--title TITLE] [--cover VERSION] [--bg KIND] [--slides ID,ID] [--force]` | Creates parents; inserts selected cover if needed. Defaults v1, default background, C06,C13,C02. Existing OUT refused unless --force, then backed up. |
| list | `--deck PATH list` | Lists ordered component, background and aria-label. |
| cover | `--deck PATH cover v1` | Versions v1=C01; v2–v5=C01-v2–C01-v5. Replaces first slide. |
| bg | `--deck PATH bg all mesh` or `bg N KIND` | default, mesh, contour, grid, band, photo. photo is a compatibility ID using local SVG geometry, not a photograph. Incompatible shells skipped/rejected with explanation. |
| variant | `--deck PATH variant N ID` | Replaces article using a catalog ID; first heading retained where possible, body replaced. |
| add | `--deck PATH add POS ID` | Inserts template at POS, including end position N+1. |
| remove | `--deck PATH remove N` | Deletes slide; cannot leave an empty deck. |
| move | `--deck PATH move SRC DST` | Moves within existing positions. |
| order | `--deck PATH order 3,1,2` | Complete permutation required, every slide exactly once. |
| set-text | `--deck PATH set-text N SELECTOR TEXT [--index N]` | Chromium CSS selector within slide; selected element text replaced, not HTML inserted. Index defaults 1. |
| check | `--deck PATH check` | Chromium layout/offline/console checks at 1440/390/960; prints FAIL/WARN. |
| pdf | `--deck PATH pdf [OUT]` | Chromium print; default PATH with .pdf extension; validates page count and 16:9 via PyMuPDF. |
| catalog | `catalog` | Prints valid template IDs, cover choices, backgrounds. |
| zip | `zip` | Runs allowlist package builder and privacy scan; runtime kit, not external decks. |

## PPTX primary workflow

`new [OUT]` defaults to `deck.pptx`; extensionless output gains `.pptx`. Supply `.html` explicitly for the legacy gallery workflow below. PPTX needs python-pptx, not Chromium, for editing. Native layout names: `cover,section,content,two-column,chart,timeline,closing`; default is six slides excluding two-column. The 31-family HTML catalog remains separate.

| PPTX command | Behavior |
|---|---|
| `new deck.pptx --title TITLE --slides cover,content,closing` | Native shapes/text, Arial, 16:9, gradient background; existing output requires `--force`. |
| `--deck file.pptx list` | Slide positions plus stable per-slide shape IDs, names and text. |
| `--deck file.pptx set-text N SHAPE_ID TEXT` | Replaces selected text frame only; retains first run style, flattens mixed formatting. |
| `--deck file.pptx add POS two-column` | Inserts core layout at 1..N+1, scaled to existing page size. |
| `--deck file.pptx remove N` / `move SRC DST` | Removes/reorders slides; at least one must remain. |
| `--deck file.pptx theme all` / `theme N` | Arial + light gradient; retains shapes and shared masters. Check contrast afterwards. |
| `--deck file.pptx bg all navy` / `bg N blue-red` | Gradient background only; valid names navy, blue-red, light. |
| `--deck file.pptx export out.html` / `export out.pdf` | Semantic approximation from current PPTX; chart data becomes tables. |
| `--deck file.pptx pdf [OUT]` | Same semantic PDF route; default source stem + .pdf. |

Work on a copy of user files. Untouched slide objects are not rasterized/replaced; advanced Office feature round-trip fidelity depends on python-pptx. Password-protected/corrupt packages may fail. Selected frame formatting is intentionally simplified. `theme` is local font/background styling, not a replacement of the Office theme/master. Native chart data remains editable in PowerPoint; no CLI data-edit command. HTML-only commands (`cover`, `variant`, `order`, `check`) are not PPTX commands.

HTML/PDF are NOT PowerPoint renders: inherited styles, masters, complex shapes, mixed runs, rotation, notes and animations lack full fidelity; groups/cropped pictures are rejected. Prefer PowerPoint export for exact rendering. PDF requires Playwright/Chromium/PyMuPDF and checks page count; `MECHA_RENDER_PYTHON` optionally selects another browser-equipped interpreter. Run `python check_pptx.py`; inspect HTML previews and reopen the PPTX in PowerPoint. See [in-PowerPoint instructions](../README.md#powerpoint-editing-and-in-powerpoint-ai).

## Example workflow

```sh
python deck.py catalog
python deck.py new demo.html --title 'Example strategy' --cover v2 --bg mesh --slides C06,C13,C02
python deck.py --deck demo.html list
python deck.py --deck demo.html cover v3
python deck.py --deck demo.html bg all contour
python deck.py --deck demo.html variant 2 C06-v2
python deck.py --deck demo.html add 3 C12
python deck.py --deck demo.html set-text 2 h3 'Illustrative results'
python deck.py --deck demo.html set-text 2 '.vx-hero-main strong' '42' --index 1
python deck.py --deck demo.html move 3 4
python deck.py --deck demo.html order 1,2,4,3,5
python deck.py --deck demo.html remove 5
python deck.py --deck demo.html check
python deck.py --deck demo.html pdf demo.pdf
python deck.py zip
```

These operations are exercised in `check_runtime.py` (its fixture uses catalog-compatible selectors). Run `list` after structural changes: slide numbers change. The illustrative command selectors above assume a heading/KPI exists in the chosen layout; consult the actual HTML if changing IDs.

## Safety and warnings

- `variant`/`cover` are destructive to body content. Heading transfer is best-effort; a template without h1–h3 only retains aria-label. The CLI prints content-not-carried warnings, not a confirmation prompt. Review before using valuable decks.
- `set-text` replaces textContent: nested markup disappears. Choose a leaf selector; `--index` disambiguates multiple matches. Missing selectors/invalid indices fail. It does not repair charts or synchronize SVG geometry when a numeric label changes.
- All sample figures are fictional. Editing chart labels does not recalculate paths, axes or percentages; replace SVG geometry consistently for real data.
- Backups live in the kit sibling `.mecha-private/runtime-backups/`; HTML/PDF writes use temporary files in the output parent followed by atomic replacement. No locking, automatic retention or restore command. Inspect/copy a backup manually. CLI does not silently clean backups.
- Styles/assets are linked relative to the kit. Moving output HTML alone breaks dependencies. Keep kit and deck locations stable or explicitly rewrite links/copy assets. ZIP includes documented kit files, not external decks or backups.
- Check warnings (e.g. small text/dense content) require visual judgement; warnings may still exit 0. A passing check is not semantic, factual, accessibility or design approval.

## Exit codes and troubleshooting

- 0: command completed; `check` can still report WARN.
- 1: validation/runtime failure; `check` failures; missing IDs/files/selector; incompatible PDF. Unhandled I/O/dependency errors also normally exit 1 with traceback.
- 2: argparse usage errors, missing arguments/unknown options. Put `--deck` before the subcommand.
- Package subprocess failures propagate their nonzero exit status.

`ModuleNotFoundError`: activate the environment and install reviewed `requirements.txt`. Missing Chromium executable: set `PLAYWRIGHT_BROWSERS_PATH` consistently for both installation and execution, then `python -m playwright install chromium`. OS library failures require platform-specific Playwright setup. The quickstart explicitly selects kit-root `.browsers`; without that environment variable, Playwright uses its standard browser cache.

Unknown ID/background/version: run `catalog`; names are case-sensitive. No `buat`, `dari-outline`, `revisi`, `rapikan` Python subcommands: these are agent workflows. Invalid deck: requires one `article.slide` per `section.g-item` with no arbitrary intervening content. Do not pass unrelated HTML. Permission failures: output parent and sibling backup/package folders must be writable. Overflow: reduce content or choose a less dense catalog layout; recheck and inspect screenshots.

[README](../README.md) · [Templates](templates.md) · [Installation](installation.md)
