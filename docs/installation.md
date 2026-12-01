# Agent installation

Official documentation checked 2026-12-01. Interfaces and account entitlements change; consult linked sources before installation. MechaDeck is a complete runtime folder, not just a prompt. Review code, then copy the entire clean kit (SKILL.md, Python, catalog, HTML, styles, assets, docs) into your chosen skill directory. Do not copy a virtual environment or browser cache. Follow [README setup](../README.md) in the copied kit, including Chromium. Each installed copy resolves assets from its own location.

## Claude Code: native skill

Project scope: `.claude/skills/mecha-deck/SKILL.md`; personal scope: `~/.claude/skills/mecha-deck/SKILL.md`. Copy the complete folder to either location, avoiding duplicate installations. Claude Code discovers skills and can invoke `/mecha-deck`; descriptions also support automatic matching. Grant terminal/file permissions intentionally. The skill does not install dependencies. Project `CLAUDE.md` can point to an existing kit instead of installing a native skill, but that is instructions/context, not skill discovery.

Sources: [Skills](https://code.claude.com/docs/en/skills), [Memory/instructions](https://code.claude.com/docs/en/memory), [CLI setup](https://code.claude.com/docs/en/setup).

## Claude Desktop/Web: uploaded skills or reference material

Where available, enable code execution/file creation, open Customize > Skills and upload a custom skill ZIP following the official packaging instructions. Include one complete `mecha-deck/` folder with SKILL.md, runtime and assets. Availability/policies depend on account and workspace. A Project document upload is reference context, **not** the same installation. Ordinary web chat cannot inspect local folders from a typed path. Desktop chat is not automatically Claude Code or a permissioned filesystem integration. Python/Chromium availability and network policy in the execution environment determine whether this runtime can generate PDFs; otherwise generate locally and upload HTML/PDF.

Sources: [Use skills](https://support.claude.com/en/articles/12512180-use-skills-in-claude), [Create custom skills](https://support.claude.com/en/articles/12512198-how-to-create-custom-skills), [What skills are](https://support.claude.com/en/articles/12512176-what-are-skills).

## Codex: native skill plus local execution

Project scope: `.agents/skills/mecha-deck/SKILL.md`; personal scope: `$HOME/.agents/skills/mecha-deck/SKILL.md`. Copy the complete kit. Invoke `$mecha-deck` or select via `/skills`; restart if discovery has not refreshed. Local Codex CLI runs within its permissions/sandbox; a cloud environment does not automatically share your laptop's filesystem. `AGENTS.md` may instead reference a kit path as project guidance, not install the skill.

Sources: [Skills](https://developers.openai.com/codex/skills/), [CLI](https://developers.openai.com/codex/cli/), [AGENTS.md](https://developers.openai.com/codex/guides/agents-md/).

## ChatGPT: distinguish surfaces

Current official guidance describes skills for supported desktop/Codex surfaces and skills within plugins for Chat/Work. Follow that surface's skill packaging/discovery process; do not assume every account or web chat installs a local SKILL.md. See [Build skills](https://learn.chatgpt.com/docs/build-skills).

For Projects, add behavior guidance under Project instructions and upload relevant documentation/examples as files. State: “Use MechaDeck's catalog and instructions; do not claim execution unless tools actually ran.” For a custom GPT, where available, put behavioral rules in Instructions; Knowledge uploads are reference material, not a Python environment or native skill installation. Check current product/workspace availability rather than assuming GPT creation is enabled.

ChatGPT web cannot browse your local filesystem from a path. Upload clean files or use an explicitly authorized integration. HTML/PDF creation requires suitable execution tools and dependencies; uploading SKILL.md alone supplies neither Python nor Chromium. If unavailable, run CLI locally and upload its results.

Sources: [Projects](https://help.openai.com/en/articles/10169521-using-projects-in-chatgpt), [GPT Knowledge](https://help.openai.com/en/articles/8843948-knowledge-in-gpts), [Codex skills](https://developers.openai.com/codex/skills/).

## Hermes: active-profile skill

Resolve the active Hermes home first: `$HERMES_HOME` if set, otherwise the installation's default `~/.hermes`. Put the complete kit at `<active-home>/skills/mecha-deck/` with SKILL.md directly inside. Do not install into another profile. Discover via skills tools and invoke `/mecha-deck` in a skill-enabled Hermes session. A server/container backend needs the kit inside its own accessible filesystem; a laptop path is not sufficient. Terminal execution follows backend permissions. Follow the runtime setup in that environment; no Hermes service/configuration changes are needed.

Sources: [Skills](https://hermes-agent.nousresearch.com/docs/user-guide/features/skills), [Context files](https://hermes-agent.nousresearch.com/docs/user-guide/features/context-files), [Documentation index](https://hermes-agent.nousresearch.com/docs/llms.txt).

## Generic agents and maintenance

An agent with local file/terminal tools can read SKILL.md and linked docs from the complete kit, then run `python deck.py` there. Agents without execution tools can help write an outline but must not claim they rendered or verified a deck. `/mecha-deck buat`, `dari-outline`, `revisi`, `rapikan` are workflow requests, not universal command registrations. Use the host's native invocation only where documented.

Update manually: preserve user decks and backups outside the installed runtime, archive the existing copy, review the replacement, replace the complete kit, recreate the environment if requirements changed, install the matching browser, run checks. Do not overwrite valuable decks blindly. Uninstall manually: identify the installation scope/profile, archive personal outputs, remove only the chosen skill folder via your file manager; remove any instruction references/uploads separately. This guide deliberately provides no automatic destructive uninstall command.

[README](../README.md) · [CLI](commands.md) · [Templates](templates.md)
