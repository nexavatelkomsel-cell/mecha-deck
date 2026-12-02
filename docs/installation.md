# Agent installation

Dokumentasi resmi untuk jalur ChatGPT/Microsoft Copilot diperiksa 2026-12-01. Menu, paket, izin workspace dapat berubah; periksa sumber terkait. Untuk outline melalui chat, ikuti [langkah pemula README](../README.md#mulai-di-sini-tanpa-terminal); referensi teks bukan instalasi executable. Untuk instalasi native/runtime lokal, tinjau kode lalu salin kit lengkap (SKILL.md, Python, catalog, HTML, styles, assets, docs) ke folder skill pilihan. Jangan salin virtual environment/cache browser. Ikuti [setup runtime README](../README.md#quickstart), termasuk Chromium. Tiap salinan runtime menggunakan aset dari lokasinya sendiri.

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

Untuk pemula, ikuti [langkah ChatGPT di README](../README.md#2-chatgpt-gunakan-sebagai-panduan-project). Prasyarat: browser, akun masuk, teks panduan yang boleh dibagikan. Tidak perlu terminal untuk outline.

1. Buat Project, lalu buka **••• > Project settings > Instructions** untuk aturan perilaku. Tambahkan `SKILL.md` dan `docs/templates.md` sebagai referensi. Batas per 2026-12-01: Free 5 file per Project dan 3 unggahan per hari; Go/Plus 25; Pro/Business/Enterprise/Edu 40. Bila format ditolak, salin-tempel teks; jangan menganggap link Markdown ikut mengunggah file.
2. Kirim prompt awal persis dari README. Hasil awal yang dituju: pertanyaan kebutuhan dan outline, bukan klaim PDF siap. Jika memakai chat biasa, berikan ulang instruksi dan referensi pada percakapan baru.
3. Setelah outline disetujui, tentukan jalur eksekusi. Untuk menjalankan CLI dibutuhkan kit lengkap, Python, dependensi dan Chromium sesuai [Quickstart](../README.md#quickstart), di lingkungan yang benar-benar dapat diakses alat. Path laptop dalam chat bukan akses filesystem.

Project instructions bukan skill native. Skills native ChatGPT (Plugins > Skills) per 2026-12-01 hanya untuk pengguna Business/Enterprise/Healthcare/Edu yang memenuhi syarat; unggahan dipindai dan format yang diterima tidak dirinci, jadi jangan menganggap `SKILL.md`/ZIP ini diterima. Chat standar belum menjalankan skrip plugin. Sumber [Build skills](https://learn.chatgpt.com/docs/build-skills) membedakan standalone skills pada desktop/Codex dari skills dalam plugin untuk Chat/Work. Ikuti discovery/packaging permukaan tersebut bila tersedia; repo ini bukan paket plugin ChatGPT dan ZIP GitHub bukan installer universal. Jangan menerapkan sintaks Codex ke chat biasa.

Custom GPT bukan jalur pemula: pembuatan GPT baru tidak tersedia di akun personal (Free/Go/Plus/Pro), dan GPT dijadwalkan pensiun 11 Desember 2026 dengan migrasi ke plugins. Pada GPT lama yang masih dapat diedit, aturan perilaku masuk **Instructions**, file referensi masuk **Knowledge**, bukan lingkungan Python. Periksa sumber resmi sebelum mengikuti panduan lama.

Unggah `SKILL.md` saja tidak memasang Python/Chromium, tidak membawa CSS/SVG, tidak membuktikan render berhasil. Bila alat tidak tersedia, lanjutkan outline/draf teks atau minta operator menjalankan CLI lokal. Output runtime MechaDeck HTML/PDF, bukan PPTX.

Sources: [Projects](https://help.openai.com/en/articles/10169521-using-projects-in-chatgpt), [GPT Knowledge](https://help.openai.com/en/articles/8843948-knowledge-in-gpts), [Codex skills](https://developers.openai.com/codex/skills/).

## Microsoft Copilot: panduan manual

Cakupan dibedakan agar tidak salah produk:

- **Consumer/akun pribadi:** Microsoft Copilot untuk percakapan pribadi; gunakan langkah salin-tempel di [README](../README.md#3-microsoft-copilot-gunakan-panduan-di-chat). Sumber yang diperiksa tidak menyediakan proses instalasi native `SKILL.md` consumer yang dapat dipastikan. Panduan ini tidak mengklaim fitur itu tersedia maupun memasang ZIP sebagai skill.
- **Microsoft 365 Copilot akun kerja/sekolah:** chat dan integrasi Microsoft 365 mengikuti lisensi serta kebijakan organisasi. Lampiran adalah konteks, bukan pemasangan skill atau izin menjalankan kode.
- **GitHub Copilot:** produk coding terpisah; bukan menu atau akun yang dimaksud langkah consumer/Microsoft 365 di sini. Tidak dicakup instalasinya dalam panduan ini.

### Akun pribadi: salin-tempel tanpa instalasi

1. Buka Microsoft Copilot melalui tautan pada [panduan memulai resmi](https://support.microsoft.com/en-us/microsoft-365-copilot/get-started-with-microsoft-365-copilot-chat), masuk dengan akun pribadi, mulai chat baru. Halaman itu ditujukan untuk Microsoft 365 Copilot Chat; jangan menganggap data/fitur kerja ikut tersedia. Per 2026-12-01 perbandingan resmi Copilot gratis tidak mencantumkan unggah file atau skills.
2. Salin teks `SKILL.md` serta `docs/templates.md` dari GitHub ke chat, beri label nama file; pecah pesan bila perlu. Jangan menempel path laptop dan berharap folder terbaca. Jangan kirim informasi rahasia.
3. Kirim prompt awal persis dari README. Periksa hasil: pertanyaan kebutuhan, outline 5 slide, ID dari panduan. Minta AI menyatakan bagian yang tidak terbaca; kirim ulang bagian itu bila perlu.
4. Setujui outline lalu minta draf isi. Untuk render HTML/PDF MechaDeck, gunakan operator/runtime lokal; chat ini tidak membuktikan Python atau Chromium telah berjalan. Panduan perlu diberikan ulang bila konteks chat baru tidak memuatnya.

Jalur consumer sengaja memakai salin-tempel: tidak mengasumsikan menu lampiran, dukungan `.md`/ZIP, atau batas file yang sama di setiap akun.

### Microsoft 365 Copilot: lampiran bila tersedia

1. Masuk ke Copilot Chat memakai akun Microsoft 365 kerja/sekolah yang diizinkan organisasi. Periksa [lisensi akun](https://support.microsoft.com/en-us/microsoft-365-copilot/what-copilot-license-do-i-have); fitur, batas, dan rollout dapat berbeda. Tidak perlu membeli paket hanya untuk mengikuti jalur outline salin-tempel.
2. Pada kotak **Message Copilot**, pilih **+ > Upload images and files** menurut [panduan menambahkan konten](https://support.microsoft.com/en-us/microsoft-365-copilot/add-content-to-microsoft-365-copilot-chat-prompts). Pilih dokumen referensi publik yang diterima antarmuka. Jika `SKILL.md`/`docs/templates.md` ditolak, salin-tempel teksnya seperti jalur akun pribadi. Jangan mengasumsikan semua ekstensi atau ZIP diterima.
3. Tulis aturan perilaku di pesan: `Ikuti panduan MechaDeck yang saya berikan; jangan mengarang data atau mengklaim eksekusi tanpa hasil alat.` Kirim prompt awal README. Hasil pertama tetap outline, bukan deck yang sudah diverifikasi.
4. Jika menu hilang, ikuti kebijakan admin atau gunakan teks publik yang diperbolehkan; jangan mencoba melewati pembatasan organisasi. Untuk HTML/PDF MechaDeck, jalankan runtime lengkap di lingkungan berizin lalu periksa hasilnya.

Dokumen lampiran bukan skill executable; tidak otomatis mendaftarkan `/mecha-deck`, memasang dependensi, atau membuka filesystem lokal. Kemampuan PowerPoint Microsoft 365 tersendiri tidak mengubah batas MechaDeck: ekspor runtime hanya HTML/PDF, bukan PPTX. Panduan Microsoft di atas diperiksa 2026-12-01; nama produk/menu sedang berubah, ikuti layar dan pemberitahuan akun.

## Hermes: active-profile skill

Resolve the active Hermes home first: `$HERMES_HOME` if set, otherwise the installation's default `~/.hermes`. Put the complete kit at `<active-home>/skills/mecha-deck/` with SKILL.md directly inside. Do not install into another profile. Discover via skills tools and invoke `/mecha-deck` in a skill-enabled Hermes session. A server/container backend needs the kit inside its own accessible filesystem; a laptop path is not sufficient. Terminal execution follows backend permissions. Follow the runtime setup in that environment; no Hermes service/configuration changes are needed.

Sources: [Skills](https://hermes-agent.nousresearch.com/docs/user-guide/features/skills), [Context files](https://hermes-agent.nousresearch.com/docs/user-guide/features/context-files), [Documentation index](https://hermes-agent.nousresearch.com/docs/llms.txt).

## Generic agents and maintenance

An agent with local file/terminal tools can read SKILL.md and linked docs from the complete kit, then run `python deck.py` there. Agents without execution tools can help write an outline but must not claim they rendered or verified a deck. `/mecha-deck buat`, `dari-outline`, `revisi`, `rapikan` are workflow requests, not universal command registrations. Use the host's native invocation only where documented.

Update manually: preserve user decks and backups outside the installed runtime, archive the existing copy, review the replacement, replace the complete kit, recreate the environment if requirements changed, install the matching browser, run checks. Do not overwrite valuable decks blindly. Uninstall manually: identify the installation scope/profile, archive personal outputs, remove only the chosen skill folder via your file manager; remove any instruction references/uploads separately. This guide deliberately provides no automatic destructive uninstall command.

[README](../README.md) · [CLI](commands.md) · [Templates](templates.md)
