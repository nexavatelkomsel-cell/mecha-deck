# Agent installation

Official documentation for the ChatGPT/Microsoft Copilot routes was checked on 2026-12-01. Menus, plans and workspace permissions can change; check the linked sources. To get an outline through chat, follow the [README beginner steps](../README.md#start-here-no-terminal-needed); text reference material is not an executable installation. For a native/local runtime installation, review the code, then copy the complete kit (SKILL.md, Python, catalog, HTML, styles, assets, docs) into your chosen skill folder. Do not copy the virtual environment/browser cache. Follow the [README runtime setup](../README.md#quickstart), including Chromium. Each runtime copy uses the assets from its own location.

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

Beginners should follow the [ChatGPT steps in the README](../README.md#2-chatgpt-use-it-as-a-project-guide). You need: a browser, a signed-in account and guide text you are allowed to share. No terminal is needed for an outline.

1. Create a Project, then open **••• > Project settings > Instructions** for the behaviour rules. Add `SKILL.md` and `docs/templates.md` as references. Limits as of 2026-12-01: Free 5 files per Project and 3 uploads per day; Go/Plus 25; Pro/Business/Enterprise/Edu 40. If the format is rejected, copy and paste the text; do not assume Markdown links upload the linked files too.
2. Send the exact starter prompt from the README. The expected first result is questions about your needs and an outline, not a claim that a PDF is ready. If you use a normal chat, give the instructions and references again in each new conversation.
3. After the outline is approved, decide how it will be executed. Running the CLI needs the complete kit, Python, dependencies and Chromium as described in [Quickstart](../README.md#quickstart), in an environment the tools can really access. A laptop path typed into chat is not filesystem access.

Project instructions are not a native skill. Native ChatGPT Skills (Plugins > Skills) are, as of 2026-12-01, only for eligible Business/Enterprise/Healthcare/Edu users; uploads are scanned and the accepted formats are not specified, so do not assume this `SKILL.md`/ZIP will be accepted. Standard chat does not yet run plugin scripts. The [Build skills](https://learn.chatgpt.com/docs/build-skills) source distinguishes standalone skills on desktop/Codex from skills inside plugins for Chat/Work. Follow that surface's discovery/packaging where available; this repository is not a ChatGPT plugin package and the GitHub ZIP is not a universal installer. Do not apply Codex syntax to normal chat.

A Custom GPT is not a beginner route: creating new GPTs is not available on personal accounts (Free/Go/Plus/Pro), and GPTs are scheduled to be retired on 11 December 2026 with migration to plugins. In older GPTs that can still be edited, behaviour rules go in **Instructions** and reference files go in **Knowledge**, which is not a Python environment. Check the official sources before following older guides.

Uploading only `SKILL.md` does not install Python/Chromium, does not bring the CSS/SVG files and does not prove rendering worked. If the tools are not available, continue with the outline/text draft or ask an operator to run the local CLI. MechaDeck runtime output is primarily PPTX, with semantic HTML/PDF exports; chat alone does not run it. See the [PowerPoint workflow](../README.md#powerpoint-editing-and-in-powerpoint-ai).

Sources: [Projects](https://help.openai.com/en/articles/10169521-using-projects-in-chatgpt), [GPT Knowledge](https://help.openai.com/en/articles/8843948-knowledge-in-gpts), [Codex skills](https://developers.openai.com/codex/skills/).

## Microsoft Copilot: manual guide

The products are listed separately so you do not mix them up:

- **Consumer/personal account:** Microsoft Copilot for personal conversations; use the copy-and-paste steps in the [README](../README.md#3-microsoft-copilot-use-the-guide-in-chat). The sources checked do not provide a native consumer `SKILL.md` installation that can be confirmed. This guide does not claim that such a feature exists and does not install a ZIP as a skill.
- **Microsoft 365 Copilot with a work/school account:** chat and Microsoft 365 integrations follow your licence and your organisation's policies. Attachments are context, not a skill installation or permission to run code.
- **GitHub Copilot:** a separate coding product; not the menu or account meant by the consumer/Microsoft 365 steps here. Its installation is not covered in this guide.

### Personal account: copy and paste, no installation

1. Open Microsoft Copilot using the link in the [official getting-started guide](https://support.microsoft.com/en-us/microsoft-365-copilot/get-started-with-microsoft-365-copilot-chat), sign in with your personal account and start a new chat. That page is written for Microsoft 365 Copilot Chat; do not assume work data/features are also available. As of 2026-12-01 the official comparison for free Copilot does not list file upload or skills.
2. Copy the text of `SKILL.md` and `docs/templates.md` from GitHub into the chat, labelled with the file names; split it into several messages if needed. Do not paste a laptop path and expect the folder to be read. Do not send confidential information.
3. Send the exact starter prompt from the README. Check the result: questions about your needs, a 5-slide outline and IDs from the guide. Ask the AI to say which parts it could not read; send those parts again if needed.
4. Approve the outline, then ask for draft content. To render MechaDeck HTML/PDF, use an operator/the local runtime; this chat does not prove that Python or Chromium has run. You need to give the guide again if a new chat does not contain it.

The consumer route deliberately uses copy and paste: it does not assume an attachment menu, `.md`/ZIP support or the same file limits on every account.

### Microsoft 365 Copilot: attachments where available

1. Sign in to Copilot Chat with a Microsoft 365 work/school account that your organisation allows. Check your [account licence](https://support.microsoft.com/en-us/microsoft-365-copilot/what-copilot-license-do-i-have); features, limits and rollout can differ. You do not need to buy a plan just to follow the copy-and-paste outline route.
2. In the **Message Copilot** box, choose **+ > Upload images and files** as described in the [guide to adding content](https://support.microsoft.com/en-us/microsoft-365-copilot/add-content-to-microsoft-365-copilot-chat-prompts). Choose public reference documents that the interface accepts. If `SKILL.md`/`docs/templates.md` is rejected, copy and paste its text as in the personal-account route. Do not assume every file extension or ZIP is accepted.
3. Write the behaviour rules in your message: `Follow the MechaDeck guide I provide; do not make up data or claim execution without tool output.` Send the README starter prompt. The first result is still an outline, not a verified deck.
4. If the menu is missing, follow your admin's policy or use public text you are allowed to share; do not try to bypass organisational restrictions. For MechaDeck HTML/PDF, run the complete runtime in a permitted environment and then check the result.

An attached document is not an executable skill; it does not automatically register `/mecha-deck`, install dependencies or open the local filesystem. Microsoft 365's own PowerPoint capabilities are separate from MechaDeck's local PPTX runtime. Copilot/Claude inside PowerPoint cannot execute this guide's local CLI; use the [copy-paste layout instructions and local editing route](../README.md#powerpoint-editing-and-in-powerpoint-ai), not an invented add-in installation. The Microsoft guidance above was checked on 2026-12-01; product and menu names are changing, so follow what your screen and account notices show.

## Hermes: active-profile skill

Resolve the active Hermes home first: `$HERMES_HOME` if set, otherwise the installation's default `~/.hermes`. Put the complete kit at `<active-home>/skills/mecha-deck/` with SKILL.md directly inside. Do not install into another profile. Discover via skills tools and invoke `/mecha-deck` in a skill-enabled Hermes session. A server/container backend needs the kit inside its own accessible filesystem; a laptop path is not sufficient. Terminal execution follows backend permissions. Follow the runtime setup in that environment; no Hermes service/configuration changes are needed.

Sources: [Skills](https://hermes-agent.nousresearch.com/docs/user-guide/features/skills), [Context files](https://hermes-agent.nousresearch.com/docs/user-guide/features/context-files), [Documentation index](https://hermes-agent.nousresearch.com/docs/llms.txt).

## Generic agents and maintenance

An agent with local file/terminal tools can read SKILL.md and linked docs from the complete kit, then run `python deck.py` there. Agents without execution tools can help write an outline but must not claim they rendered or verified a deck. `/mecha-deck buat`, `dari-outline`, `revisi`, `rapikan` are workflow requests, not universal command registrations. Use the host's native invocation only where documented.

Update manually: preserve user decks and backups outside the installed runtime, archive the existing copy, review the replacement, replace the complete kit, recreate the environment if requirements changed, install the matching browser, run checks. Do not overwrite valuable decks blindly. Uninstall manually: identify the installation scope/profile, archive personal outputs, remove only the chosen skill folder via your file manager; remove any instruction references/uploads separately. This guide deliberately provides no automatic destructive uninstall command.

[README](../README.md) · [CLI](commands.md) · [Templates](templates.md)
