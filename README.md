# MechaDeck

Editable, offline HTML/CSS/SVG presentation components plus a deterministic Python CLI. Output is HTML or landscape 16:9 PDF, **not PPTX**. All sample labels and figures are fictional demonstration content, not business evidence. Replace them before presenting.

## Contents

`catalog.json` is the component source of truth: 31 families, 70 previews, four premium cover layouts plus the base cover, five alternative content backgrounds plus default. `build_gallery.py` generates the gallery, reusable templates and [template catalog](docs/templates.md). Shared styles and local SVG architecture illustrations require no CDN, stock photography or bundled fonts. System Arial is used. No third-party image rights are granted; asset provenance is in `assets/covers/provenance.json`. No repository-wide author license is asserted: obtain the owner's permission for redistribution/use beyond applicable law.

![Clean desktop gallery](examples/gallery-1440.png)

[Mobile screenshot](examples/gallery-390.png) · [960px screenshot](examples/gallery-960.png) · [Sample PDF](examples/sample-deck.pdf)

## Quickstart

Python 3.10+ recommended; the verification environment used Python 3.13.5. Review `requirements.txt` before installing. Playwright and PyMuPDF are needed for browser editing/checks/PDF and privacy validation; stdlib suffices for catalog/basic layout editing/build.

```sh
git clone https://github.com/nexavatelkomsel-cell/mecha-deck.git
cd mecha-deck
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements.txt
export PLAYWRIGHT_BROWSERS_PATH="$PWD/.browsers"
python -m playwright install chromium
python build_gallery.py
python deck.py catalog
python deck.py new demo.html --title 'Example strategy' --cover v2 --bg mesh --slides C06,C13,C02
python deck.py --deck demo.html check
python deck.py --deck demo.html pdf demo.pdf
```

Alternatively, after cloning:

```sh
uv venv .venv
. .venv/bin/activate
uv pip install -r requirements.txt
export PLAYWRIGHT_BROWSERS_PATH="$PWD/.browsers"
python -m playwright install chromium
```

On Windows activate `.venv\Scripts\Activate.ps1` and set `$env:PLAYWRIGHT_BROWSERS_PATH="$PWD/.browsers"` in PowerShell. Chromium may require OS libraries: consult [Playwright installation](https://playwright.dev/python/docs/browsers) rather than applying privileged package changes blindly. Browser installation needs network; the generated gallery itself works offline. Open `index.html` directly in a browser; `templates/components.html` contains the same editable slide markup. Do not run untrusted HTML with local file access.

## CLI and editing

Global `--deck PATH` **precedes** the subcommand; default is `example-deck.html`. Slides and selector `--index` use 1-based numbering. Full syntax, tested workflow, warnings and exit codes: [commands](docs/commands.md).

```text
python deck.py [--deck PATH] new OUT [--title TITLE] [--cover v1..v5] [--bg KIND] [--slides IDS] [--force]
python deck.py [--deck PATH] list
python deck.py [--deck PATH] cover VERSION
python deck.py [--deck PATH] bg all|N KIND
python deck.py [--deck PATH] variant N ID
python deck.py [--deck PATH] add POS ID
python deck.py [--deck PATH] remove N
python deck.py [--deck PATH] move SRC DST
python deck.py [--deck PATH] order SEQ
python deck.py [--deck PATH] set-text N SELECTOR TEXT [--index N]
python deck.py [--deck PATH] check
python deck.py [--deck PATH] pdf [OUT]
python deck.py catalog
python deck.py zip
```

`cover` and `variant` replace template content, not just styling. Only the first heading/aria-label is carried over; body content may be lost. Read the content-not-carried warning and inspect the result. Background changes preserve content but skip cover/dark/transition/premium shells. `set-text` uses CSS selectors; broad selectors can flatten nested markup. Keep selectors specific, e.g. `h3` or `.kpi-value`; inspect `list` and the HTML first.

HTML and PDF writes use a same-directory temporary file then `os.replace`. Before overwriting an existing deck/PDF, the CLI copies it into the kit's sibling `.mecha-private/runtime-backups/` directory. This directory must be writable; backups are local, not included in the public kit. Atomic replacement is not a concurrent-edit lock or a durability guarantee. Keep independent backups for valuable work.

New decks link relatively to this kit's `styles/` and `assets/`, even when created outside the kit. Moving only the HTML breaks those links; preserve relative locations or edit links and copy dependencies. PDF is self-contained after export. `zip` packages the runtime kit and documented examples, not arbitrary external decks; output is the sibling `.mecha-private/packages/` directory, never committed. Packaging invokes the privacy check first.

## Agents

[Installation guide](docs/installation.md) distinguishes native skills from uploaded reference documents and actual local execution. Install the **complete kit**, not only `SKILL.md`. A Markdown file does not universally auto-register slash commands.

The following are natural-language workflow aliases for an agent, **not Python subcommands**:

- `/mecha-deck buat`: gather objective, audience, outline; compose a new deck.
- `/mecha-deck dari-outline`: map approved outline sections to catalog IDs.
- `/mecha-deck revisi`: edit requested slides; preserve unrelated content.
- `/mecha-deck rapikan`: check layout and propose targeted fixes.

Native invocation syntax depends on the host: Claude Code can expose `/mecha-deck`, Codex uses `$mecha-deck`; generic chat can simply be asked to follow the uploaded instructions. The skill itself installs no execution tools. Chat web cannot read your local filesystem from a path in a prompt.

## Rebuild and checks

```sh
python build_gallery.py
python check_runtime.py
python check_skill.py
python check_privacy.py
python deck.py zip
```

`check_runtime.py` exercises editing/invalid inputs, browser rendering at 1440/390/960, offline requests, overflow, all covers/backgrounds and PDF page ratio. It regenerates clean screenshots and sample PDF. `check_skill.py` validates skill metadata and local documentation links. `check_privacy.py` scans publishable bytes plus PDF text/metadata; it is a denylist regression guard, **not proof that unknown secrets or text rasterized in arbitrary images are safe**. Human privacy review remains required. Do not add confidential assets, real identities or unlicensed imagery.

[Verification record](docs/verification.md) records actual execution and limits. This workspace does not publish itself; repository publication follows independent QA. No old source PDFs, reference renders, private audit material, environments or backups are included.
