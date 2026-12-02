---
name: mecha-deck
description: Create and edit native editable PowerPoint PPTX presentations using MechaDeck core layouts; export semantic HTML/PDF or use the existing offline HTML gallery.
---

# MechaDeck

Read [README](README.md), [CLI reference](docs/commands.md), [template catalog](docs/templates.md). Install the complete runtime; see [agent installation](docs/installation.md). Resolve all scripts/assets relative to this skill folder, not the user's current directory.

Gather audience, objective, approved outline and verified content. Use `python deck.py catalog` for valid IDs. Compose with `new`; global `--deck PATH` goes before subsequent subcommands. All slide numbers are 1-based. Natural-language aliases `buat`, `dari-outline`, `revisi`, `rapikan` mean compose/from-outline/revise/tidy; they are not Python subcommands. SKILL.md alone does not universally register slash commands; use the host's documented native invocation.

Preserve unrelated content. Explain body-content loss before cover/variant replacement; inspect backup and warnings. Use specific leaf CSS selectors for set-text. Sample numbers/labels are fictional; never present them as facts. Numeric text edits do not recalculate chart geometry. Never incorporate private identifiers, confidential source imagery or unlicensed assets. Keep decks and outputs under user-authorized paths.

## Visual quality gate

- No gratuitous full-height edge rails, arbitrary stripes or replacement accents. Delete decoration that has no clear compositional purpose; whitespace is not a defect to fill. Keep meaningful chart axes, functional borders and labeled data encodings.
- Establish one primary message, deliberate hierarchy and consistent alignment/spacing. Use readable type and contrast; do not shrink content to hide overflow. Split or simplify with user permission instead of clipping.
- Preserve approved gradients/background variants; do not apply accents mechanically to every slide. A panel or sidebar must organize real content, not disguise an empty stripe.
- Inspect screenshots with the actual final content at presentation size, not placeholders alone. Check every slide for overlap, clipping, legibility, asset distortion and excessive decoration. Inspect responsive gallery views where relevant. Report renderer limitations explicitly.
- Run `python check_visual.py` for the narrow full-height left-edge stripe regression. This is not an automatic beauty test or a substitute for visual inspection.

PPTX is primary: `python deck.py new deck.pptx --title 'Approved title'` creates six native editable slides (cover, section, content, chart, timeline, closing). Optional `two-column` is also supported. Arial, 16:9, approved gradients; no slide-sized screenshots. The HTML gallery's 31 families are not all available natively. Use `--deck file.pptx list`, then `set-text N SHAPE_ID TEXT`, `add POS LAYOUT`, `remove N`, `move SRC DST`, `theme all|N`, `bg all|N navy|blue-red|light`. Always work on a copy of a user file, preserve untouched objects and inspect PowerPoint save fidelity. `set-text` flattens the selected frame's mixed formatting; `theme` changes Arial/background only. Native charts retain editable embedded data; text edits do not change chart data.

Use `--deck file.pptx export file.html` or `export file.pdf` from the current PPTX source. These are semantic HTML/Chromium approximations, NOT PowerPoint rendering: charts become data tables; inherited formatting, masters, rotations, animation, complex geometry and mixed runs lack full fidelity. Groups/cropped pictures are rejected; unsupported Office features may fail. Use PowerPoint's own export for faithful rendering. Run `python check_pptx.py`, inspect previews, reopen the PPTX in PowerPoint before delivery. PDF needs Playwright/PyMuPDF; editing needs python-pptx. See [PowerPoint workflow and copy-paste prompt](README.md#powerpoint-editing-and-in-powerpoint-ai).

In Copilot/Claude inside PowerPoint, paste that prompt and the relevant rules into the available AI interface; ask it to apply native edits to the open presentation, preserve unrelated content, save a separate PPTX copy. This guide does not install an add-in or let those interfaces run `deck.py`. If a requested edit is unavailable, give the local CLI route; never invent product capabilities or file execution.

For existing HTML decks, run `check` after edits, inspect output, then `pdf` if requested. HTML files depend on relative kit styles/assets; moving HTML alone breaks links. Web chat cannot read local folders just from paths. Do not claim execution or success without actual tool output; report missing Python/Chromium/tools. No publication, paid services, commits or pushes without the user's permission.
