# MechaDeck

Editable, offline HTML/CSS/SVG presentation components plus a deterministic Python CLI. Output is HTML or landscape 16:9 PDF, **not PPTX**. All sample labels and figures are fictional demonstration content, not business evidence. Replace them before presenting.

## Contents

`catalog.json` is the component source of truth: 31 families, 70 previews, four premium cover layouts plus the base cover, five alternative content backgrounds plus default. `build_gallery.py` generates the gallery, reusable templates and [template catalog](docs/templates.md). Shared styles and local SVG architecture illustrations require no CDN, stock photography or bundled fonts. System Arial is used. No third-party image rights are granted; asset provenance is in `assets/covers/provenance.json`. No repository-wide author license is asserted: obtain the owner's permission for redistribution/use beyond applicable law.

![Clean desktop gallery](examples/gallery-1440.png)

[Mobile screenshot](examples/gallery-390.png) · [960px screenshot](examples/gallery-960.png) · [Sample PDF](examples/sample-deck.pdf)

## Mulai di sini: tanpa terminal

MechaDeck membantu menyusun presentasi HTML/PDF, **bukan PPTX**. Bagian ini hanya untuk **ChatGPT** dan **Microsoft Copilot** (bukan GitHub Copilot). Hasil lewat chat: pertanyaan kebutuhan, outline, dan pilihan ID layout. Chat tidak menjalankan `deck.py`; file HTML/PDF jadi butuh [runtime lokal](#quickstart).

Prasyarat: browser, akun ChatGPT atau Microsoft Copilot, topik presentasi. Tidak perlu git, terminal, atau Python untuk outline. Bagikan hanya bahan publik atau yang boleh dibagikan; angka contoh bukan fakta. Menu dan batas di bawah diperiksa 2026-12-01 dan dapat berubah.

### 1. Ambil file MechaDeck

1. Buka [repositori MechaDeck](https://github.com/nexavatelkomsel-cell/mecha-deck.git) di browser.
2. Klik tombol **Code**, lalu **Download ZIP**. Ini mengunduh folder, bukan memasang skill ke AI.
3. Ekstrak ZIP melalui **Extract All/Ekstrak Semua**. Buka folder hasil ekstrak; pastikan terlihat `SKILL.md`, `catalog.json`, `docs`, `styles`, dan `assets`.
4. Buka `index.html` dengan browser untuk melihat galeri. Simpan folder lengkap; jangan pindahkan HTML saja.
5. Untuk chat cukup dua file: `SKILL.md` dan `docs/templates.md`. Buka masing-masing di halaman GitHub, lalu pakai tombol **Copy raw file** (salin teks) atau **Download raw file** (unduh satu file).

### 2. ChatGPT: gunakan sebagai panduan Project

Ini **instruksi dan file referensi Project**, bukan instalasi skill native atau jaminan eksekusi Python. Menu, unggahan, dan alat mengikuti paket serta pengaturan workspace; sumber resmi: [Projects](https://help.openai.com/en/articles/10169521-using-projects-in-chatgpt).

Batas paket per 2026-12-01 (FAQ unggahan file OpenAI): file per Project Free 5, Go/Plus 25, Pro/Business/Enterprise/Edu 40; akun Free maksimal 3 unggahan per hari. Dua file MechaDeck muat di semua paket tersebut.

1. Masuk ke ChatGPT melalui browser. Di sidebar **Projects**, pilih **New project** (ikon +), beri nama `MechaDeck`, lalu buat project.
2. Buka menu project **••• > Project settings > Instructions**. Tempel: `Ikuti panduan MechaDeck yang saya berikan. Tanyakan audiens, tujuan, outline, dan sumber data. Jangan mengarang angka. Jangan mengaku menjalankan Python, merender HTML, atau membuat PDF tanpa hasil alat yang nyata.`
3. Tambahkan `SKILL.md` dan `docs/templates.md` sebagai file referensi project. Bila format ditolak atau kuota habis, buka kedua file di GitHub, salin teksnya, lalu tempel ke chat dalam beberapa pesan berlabel nama file. Tunggu sampai AI mengonfirmasi bahan terbaca. File yang dirujuk dari Markdown tidak otomatis ikut terbaca.
4. Di chat dalam project, kirim prompt persis di bawah. Ganti topik/audiens bila perlu.
5. Periksa hasil awal: pertanyaan kebutuhan, lalu outline 5 slide dengan pilihan layout dari panduan. Setujui outline sebelum meminta pengerjaan. Jika diminta file HTML/PDF, AI harus menyatakan alat/file runtime yang masih kurang, bukan memberikan klaim sukses palsu.

```text
Gunakan panduan MechaDeck yang saya berikan. Saya ingin 5 slide tentang rencana kegiatan komunitas untuk anggota baru. Tanyakan tujuan dan data yang belum ada; jangan mengarang angka. Usulkan outline dan ID layout dari docs/templates.md, lalu tunggu persetujuan saya. Jangan mengaku membuat HTML/PDF sebelum benar-benar menjalankan alat dan memberikan hasilnya.
```

Tidak melihat Projects? Mulai chat biasa, tempel instruksi langkah 2 serta teks panduan langkah 3, lalu kirim prompt yang sama; ulangi konteks saat pindah chat. Jangan mencari tombol upload ZIP universal. Custom GPT tidak diperlukan; akun personal tidak dapat membuat GPT baru. Skills native ChatGPT hanya untuk workspace Business/Enterprise/Healthcare/Edu yang memenuhi syarat dan berbeda dari langkah ini; lihat [rincian ChatGPT](docs/installation.md#chatgpt-distinguish-surfaces).

### 3. Microsoft Copilot: gunakan panduan di chat

Bagian ini untuk **Microsoft Copilot akun pribadi/consumer**, bukan GitHub Copilot. Tidak ada proses instalasi native `SKILL.md` consumer yang terverifikasi dari sumber resmi yang diperiksa; gunakan salin-tempel, bukan “Install skill ZIP”. Microsoft 365 Copilot akun kerja/sekolah memiliki izin, lisensi, dan menu tersendiri. Sumber serta langkah lampiran Microsoft 365: [rincian Copilot](docs/installation.md#microsoft-copilot-panduan-manual).

1. Buka Microsoft Copilot di browser (`copilot.com`), masuk menggunakan akun pribadi, lalu mulai percakapan baru. Tautan resmi Microsoft ada di [rincian Copilot](docs/installation.md#microsoft-copilot-panduan-manual).
2. Di GitHub, buka `SKILL.md`. Salin teksnya. Kirim pesan `Berikut panduan MechaDeck; baca sebagai instruksi kerja untuk percakapan ini:` lalu tempel teks tersebut. Lakukan hal sama untuk `docs/templates.md`, dengan label nama file. Pecah menjadi beberapa pesan jika terlalu panjang; jangan mengirim path lokal saja.
3. Kirim prompt contoh pada bagian ChatGPT di atas. Tidak perlu mengetik slash command atau memasang Python untuk tahap outline.
4. Hasil yang diharapkan: pertanyaan kebutuhan dan outline 5 slide beserta ID layout yang benar-benar ada dalam panduan. Jika panduan belum terbaca, kirim ulang bagian terkait; jangan terima ID rekaan.
5. Sesudah outline disetujui, minta draf isi. Untuk deck MechaDeck HTML/PDF yang benar-benar dirender, gunakan folder lengkap dan [runtime lokal](#quickstart) atau bantuan operator. Chat yang menerima panduan saja belum menjalankan `deck.py`.

Batas akun: halaman resmi perbandingan Copilot gratis tidak mencantumkan unggah file atau skills, jadi salin-tempel adalah jalur utama. Microsoft menerapkan batas pemakaian wajar tanpa angka publik. Copilot Microsoft 365 dapat memiliki fitur pembuatan PowerPoint sendiri; itu **bukan ekspor PPTX MechaDeck**. GitHub Copilot adalah alat coding terpisah, bukan akun/menu pemasangan pada langkah ini.

### Kendala umum

- **Unggah ditolak/menu berbeda:** periksa paket, batas unggahan, serta izin admin; gunakan salin-tempel teks publik, mulai dari `SKILL.md`. Jangan mengubah ekstensi ZIP agar terlihat seperti dokumen.
- **Pesan batas/fitur hilang di Copilot:** batas pemakaian wajar, bukan galat; coba lagi nanti atau lanjutkan dengan salin-tempel.
- **AI mengaku sudah membuat PDF/PPTX atau menjalankan Python:** minta bukti file/keluaran alat; tanpa bukti, anggap belum dibuat.
- **AI tidak mengenal layout:** berikan teks `docs/templates.md`; untuk pekerjaan runtime tambahkan `catalog.json` dan seluruh file yang diperlukan. Unggahan satu Markdown tidak membawa folder lain.
- **Tidak ada file unduhan/PDF:** minta AI menyebutkan alat yang tersedia. Outline atau kode dalam chat bukan bukti file berhasil dibuat; gunakan runtime lokal jika Python/Chromium tidak tersedia.
- **HTML tanpa gaya/gambar:** ekstrak lengkap, buka dari folder aslinya; pertahankan `styles/` dan `assets/` pada lokasi relatifnya.

### Agent lain

- [Claude Code](docs/installation.md#claude-code-native-skill)
- [Claude Desktop/Web](docs/installation.md#claude-desktopweb-uploaded-skills-or-reference-material)
- [Codex](docs/installation.md#codex-native-skill-plus-local-execution)
- [Hermes](docs/installation.md#hermes-active-profile-skill)
- [Agent generik dan pemeliharaan](docs/installation.md#generic-agents-and-maintenance)

## Quickstart

Opsional untuk operator yang ingin menghasilkan HTML/PDF secara lokal. Bukan syarat memakai panduan chat di atas. Jalankan perintah di terminal dari folder kit; hasil sukses yang dituju: `demo.html`, pemeriksaan tanpa error, lalu `demo.pdf`. Jangan lanjut bila perintah gagal.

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

Alias di atas adalah permintaan bahasa alami, bukan slash command universal. Gunakan sintaks native hanya pada host yang mendokumentasikannya; lihat tautan Agent lain. Panduan ini tidak memasang alat eksekusi. Chat web tidak dapat membaca folder lokal hanya dari path dalam prompt.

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
