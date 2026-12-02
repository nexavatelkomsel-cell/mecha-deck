# MechaDeck

Editable PowerPoint presentations plus offline HTML/CSS/SVG components and a deterministic Python CLI. **PPTX is the primary output**; HTML and landscape 16:9 PDF remain available. Native PPTX phase 1 covers cover, section, content, two-column, chart, timeline and closing layouts; the 31-family HTML gallery is separate. All sample labels and figures are fictional demonstration content, not business evidence. Replace them before presenting.

## Contents

`catalog.json` is the component source of truth: 31 families, 70 previews, four premium cover layouts plus the base cover, five alternative content backgrounds plus default. `build_gallery.py` generates the gallery, reusable templates and [template catalog](docs/templates.md). Shared styles and local SVG architecture illustrations require no CDN, stock photography or bundled fonts. System Arial is used. No third-party image rights are granted; asset provenance is in `assets/covers/provenance.json`. No repository-wide author license is asserted: obtain the owner's permission for redistribution/use beyond applicable law.

![Clean desktop gallery](examples/gallery-1440.png)

[Mobile screenshot](examples/gallery-390.png) · [960px screenshot](examples/gallery-960.png) · [Sample PDF](examples/sample-deck.pdf)

## Start here: no terminal needed

MechaDeck builds editable PPTX locally, with optional semantic HTML/PDF exports. This section covers only **ChatGPT** and **Microsoft Copilot** (not GitHub Copilot). What you get through chat: questions about your needs, an outline and a choice of layout IDs. Chat does not run `deck.py`; finished HTML/PDF files need the [local runtime](#quickstart).

You need: a web browser, a ChatGPT or Microsoft Copilot account and a presentation topic. You do not need git, a terminal or Python to get an outline. Share only public material or material you are allowed to share; sample figures are not facts. The menus and limits below were checked on 2026-12-01 and may change.

### 1. Get the MechaDeck files

1. Open the [MechaDeck repository](https://github.com/nexavatelkomsel-cell/mecha-deck.git) in your browser.
2. Click the **Code** button, then **Download ZIP**. This downloads a folder; it does not install a skill into any AI.
3. Unzip the file with **Extract All**. Open the extracted folder and check that you can see `SKILL.md`, `catalog.json`, `docs`, `styles` and `assets`.
4. Open `index.html` in your browser to view the gallery. Keep the whole folder together; do not move the HTML file on its own.
5. For chat you only need two files: `SKILL.md` and `docs/templates.md`. Open each one on its GitHub page, then use the **Copy raw file** button (copies the text) or **Download raw file** (downloads that one file).

### 2. ChatGPT: use it as a Project guide

This is **Project instructions plus reference files**, not a native skill installation and not a guarantee that Python will run. Menus, uploads and tools depend on your plan and workspace settings; official source: [Projects](https://help.openai.com/en/articles/10169521-using-projects-in-chatgpt).

Plan limits as of 2026-12-01 (OpenAI file upload FAQ): files per Project are Free 5, Go/Plus 25, Pro/Business/Enterprise/Edu 40; Free accounts can upload at most 3 files per day. The two MechaDeck files fit within all of these plans.

1. Sign in to ChatGPT in your browser. In the **Projects** sidebar, choose **New project** (the + icon), name it `MechaDeck` and create the project.
2. Open the project menu **••• > Project settings > Instructions**. Paste: `Follow the MechaDeck guide I provide. Ask about the audience, goal, outline and data sources. Do not make up numbers. Do not claim to have run Python, rendered HTML or created a PDF without real tool output.`
3. Add `SKILL.md` and `docs/templates.md` as project reference files. If the format is rejected or your quota is used up, open both files on GitHub, copy their text and paste it into the chat over several messages, each labelled with the file name. Wait until the AI confirms it has read the material. Files that the Markdown links to are not read automatically.
4. In a chat inside the project, send the exact prompt below. Change the topic/audience if needed.
5. Check the first result: questions about your needs, then a 5-slide outline with layout choices taken from the guide. Approve the outline before asking for the work to be done. If you ask for HTML/PDF files, the AI must say which runtime tools/files are still missing instead of giving a false success claim.

```text
Use the MechaDeck guide I provided. I want 5 slides about a community activity plan for new members. Ask about the goal and any data that is missing; do not make up numbers. Propose an outline and layout IDs from docs/templates.md, then wait for my approval. Do not claim to have created HTML/PDF until you have actually run the tools and shown me the output.
```

Cannot see Projects? Start a normal chat, paste the instructions from step 2 and the guide text from step 3, then send the same prompt; repeat this context whenever you move to a new chat. Do not look for a universal ZIP upload button. A Custom GPT is not needed; personal accounts cannot create new GPTs. Native ChatGPT Skills are only for eligible Business/Enterprise/Healthcare/Edu workspaces and are different from these steps; see [ChatGPT details](docs/installation.md#chatgpt-distinguish-surfaces).

### 3. Microsoft Copilot: use the guide in chat

This section is for **Microsoft Copilot with a personal/consumer account**, not GitHub Copilot. The official sources checked do not confirm any native consumer `SKILL.md` installation; use copy and paste, not "Install skill ZIP". Microsoft 365 Copilot with a work/school account has its own permissions, licences and menus. Sources and Microsoft 365 attachment steps: [Copilot details](docs/installation.md#microsoft-copilot-manual-guide).

1. Open Microsoft Copilot in your browser (`copilot.com`), sign in with your personal account and start a new conversation. Official Microsoft links are in the [Copilot details](docs/installation.md#microsoft-copilot-manual-guide).
2. On GitHub, open `SKILL.md` and copy its text. Send the message `Here is the MechaDeck guide; read it as working instructions for this conversation:` and then paste the text. Do the same for `docs/templates.md`, labelled with the file name. Split it into several messages if it is too long; do not send only a local file path.
3. Send the sample prompt from the ChatGPT section above. You do not need to type a slash command or install Python for the outline stage.
4. Expected result: questions about your needs and a 5-slide outline with layout IDs that really exist in the guide. If the guide has not been read, send the relevant part again; do not accept made-up IDs.
5. Once the outline is approved, ask for draft content. For a MechaDeck HTML/PDF deck that is actually rendered, use the complete folder and the [local runtime](#quickstart) or ask an operator for help. A chat that has only received the guide has not run `deck.py`.

Account limits: Microsoft's official comparison page for free Copilot does not list file upload or skills, so copy and paste is the main route. Microsoft applies fair-use limits without published numbers. Microsoft 365 Copilot may have its own PowerPoint creation features; that is **not a MechaDeck PPTX export**. GitHub Copilot is a separate coding tool, not the account/menu used in these steps.

### Common problems

- **Upload rejected/menus look different:** check your plan, upload limits and admin permissions; copy and paste the public text instead, starting with `SKILL.md`. Do not rename a ZIP file to make it look like a document.
- **Limit message/missing feature in Copilot:** this is a fair-use limit, not an error; try again later or continue with copy and paste.
- **The AI claims it already made a PDF/PPTX or ran Python:** ask for the file or tool output as proof; without proof, assume it has not been made.
- **The AI does not recognise the layouts:** give it the text of `docs/templates.md`; for runtime work also add `catalog.json` and every other required file. Uploading one Markdown file does not bring the other folders with it.
- **No downloadable file/PDF:** ask the AI to list the tools it has. An outline or code in the chat is not proof that a file was created; use the local runtime if Python/Chromium is not available.
- **HTML without styling/images:** extract the whole ZIP and open the file from its original folder; keep `styles/` and `assets/` in their relative locations.

### Other agents

- [Claude Code](docs/installation.md#claude-code-native-skill)
- [Claude Desktop/Web](docs/installation.md#claude-desktopweb-uploaded-skills-or-reference-material)
- [Codex](docs/installation.md#codex-native-skill-plus-local-execution)
- [Hermes](docs/installation.md#hermes-active-profile-skill)
- [Generic agents and maintenance](docs/installation.md#generic-agents-and-maintenance)

## PowerPoint editing and in-PowerPoint AI

Use the local CLI for real file editing, including existing user `.pptx` files. Work on a copy and close it in PowerPoint first. `python-pptx==1.0.2` is required; password-protected, corrupt or unsupported Office packages are not guaranteed to open. Untouched shapes are retained, not rasterized. Save fidelity for advanced Office features is limited by python-pptx; inspect a copy in PowerPoint before replacing valuable originals.

```sh
python deck.py new demo.pptx --title 'Fictional workshop' --slides cover,section,content,chart,timeline,closing
python deck.py --deck demo.pptx list
# Use the shape ID printed by list, not its ordinal position:
python deck.py --deck demo.pptx set-text 1 3 'Approved workshop title'
python deck.py --deck demo.pptx add 3 two-column
python deck.py --deck demo.pptx move 3 4
python deck.py --deck demo.pptx remove 4
python deck.py --deck demo.pptx theme all
python deck.py --deck demo.pptx bg 1 blue-red
python deck.py --deck demo.pptx export demo.html
python deck.py --deck demo.pptx export demo.pdf
```

`new` without an output defaults to `deck.pptx`; an extensionless output gains `.pptx`. `list` shows slide positions and shape IDs. `set-text` replaces only the selected frame, retaining its first run style, not mixed formatting. `theme` applies Arial and a light gradient without deleting objects or changing shared masters; check contrast on existing content. `bg` supports `navy`, `blue-red`, `light`. New core slides fit the existing page size. Charts are native editable PowerPoint charts with embedded data; edit their data in PowerPoint, not through text replacement.

Exports read the current PPTX, including text edits. HTML/PDF are **semantic approximations, not PowerPoint rendering**: chart data becomes a table; mixed runs, inherited styling, rotations, animation, notes, masters and complex shape geometry are not faithfully reproduced. Groups and cropped pictures are rejected. Other advanced objects may fail or lose visual fidelity; use PowerPoint's own export for faithful output. PDF uses HTML + Chromium and validates page count. PPTX does not require Chromium for editing. Optional `MECHA_RENDER_PYTHON` selects another Python executable with Playwright/PyMuPDF for PDF rendering.

Copilot/Claude inside PowerPoint do not run this local `deck.py` through this guide. This is not an Office add-in, manifest, ribbon command or automatic skill installation. Use the AI interface available in your licensed PowerPoint installation; paste the following instructions with the relevant guide text. Available edits depend on that product/account; if it cannot perform an edit, use the local CLI above. Never treat a chat response as proof of an edited file.

```text
Follow MechaDeck on the open presentation. Preserve all unrelated slides, objects and verified content. Propose only the requested edits first. Prefer native editable text/shapes and native charts with editable data. Use Arial, readable contrast, aligned spacing and 16:9 for new presentations; preserve an existing presentation's size. Use navy or blue-red gradient backgrounds for cover/section/closing, a light gradient for content. No decorative left-edge vertical blue rails or generic accent stripes. Core layouts: cover, section, content, two-column, chart, timeline, closing. Never invent figures. Do not claim to run deck.py. State unsupported edits; save a separate PPTX copy first. PPTX is primary; use PowerPoint's own HTML/PDF options only where actually available, otherwise ask for the local CLI semantic export.
```

## Quickstart

For local operators: install the runtime below, then run the PPTX workflow above. The HTML workflow below remains supported independently. Do not continue if a command fails.

Python 3.10+ recommended; the verification environment used Python 3.13.5. Review `requirements.txt` before installing. python-pptx handles PPTX; Playwright/PyMuPDF handle browser editing/checks/PDF and privacy validation. Stdlib suffices for HTML catalog/basic layout editing/build.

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

The aliases above are natural-language requests, not universal slash commands. Use native syntax only on hosts that document it; see the Other agents links. This guide does not install any execution tools. Web chat cannot read a local folder just from a path in the prompt.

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
