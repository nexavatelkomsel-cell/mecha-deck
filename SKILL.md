---
name: mecha-deck
description: Compose and revise editable offline HTML slide decks using MechaDeck components; export validated 16:9 PDFs with the local Python runtime.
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

Run `check` after edits, inspect rendered output, then `pdf` if requested. HTML/PDF only, not PPTX. Files depend on relative kit styles/assets; moving HTML alone breaks links. Web chat cannot read local folders just from paths. Do not claim execution or success without actual tool output; report missing Python/Chromium/tools. No publication, paid services, commits or pushes without the user's permission.
