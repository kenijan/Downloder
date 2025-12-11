# Universal Media Downloader 🎯

A Python CLI tool that downloads media from **YouTube** (via `yt-dlp`) and **Telegram** (via `Telethon`). Supports batch YouTube links with audio/video choices, and Telegram message or range downloads with automatic saving to a `downloads` folder.

---

## Features

- YouTube:
  - Batch URL input
  - Choose Audio (MP3) or Video (MP4)
  - Optional quality selector
  - Uses `yt-dlp` for reliable quality and format selection

- Telegram:
  - Download media from message links
  - Support for numeric channel links (`t.me/c/.../id`) and public channels
  - Message ID range downloads (e.g., `.../100-110`)
  - Downloads stored in `downloads/`

- Cross-cutting:
  - Automatic `downloads/` folder creation
  - Graceful error handling (continues after failures)
  - Simple CLI menu for easy use

---

## Requirements

- Python 3.8+ (3.9 recommended)
- `yt-dlp` (CLI)
- `telethon` (for Telegram downloads)
- `python-dotenv` (optional, for `.env` config)
- `ffmpeg` (recommended for audio conversion)

Install with pip:

```bash
pip install -U yt-dlp telethon python-dotenv
For Termux (quick installer provided):

# On Termux:
pkg update -y
pkg upgrade -y
pkg install -y python ffmpeg
python -m pip install --upgrade pip
pip install yt-dlp telethon python-dotenv

Telegram API Setup

Create a .env file in the project directory with:

API_ID=your_api_id
API_HASH=your_api_hash


You can also input them at runtime if .env isn't configured.

Get credentials from https://my.telegram.org
 (Log in → API development tools).

Usage

Run the script:

python downloader.py


Menu options:

1 — YouTube: paste links, type end when done, choose audio/video, optional quality.

2 — Telegram: paste Telegram message links (or ranges), type end when done.

3 — Preflight checks (reports missing tools).

4 — Exit.

Downloads are saved to ./downloads.

Example: YouTube audio download

Run script and choose 1.

Paste https://www.youtube.com/watch?v=... and press Enter.

Type end.

Choose 1 for audio.

Wait for yt-dlp to finish — files stored in downloads/.

Example: Telegram message download

Fill .env with API credentials or provide when asked.

Run script and choose 2.

Paste a Telegram link like:

https://t.me/c/12345678/45 (private channel format)

https://t.me/yourchannel/45 (public channel)

For ranges: https://t.me/c/12345678/100-105

Type end to start download.

Legal & Safety

Only download media you have permission to access.

Respect copyright and privacy laws.

Use Telegram mode only for channels/groups you are allowed to access.

Troubleshooting

yt-dlp not found: Ensure yt-dlp is installed and on PATH. pip install -U yt-dlp

Telethon import errors: pip install telethon python-dotenv

Telegram auth errors: check API_ID / API_HASH and network.

License & Author

Created by Kenijan. Use responsibly.


---

## Quick checklist (run these locally)

1. Create a project folder:
```bash
mkdir ~/universal-downloader
cd ~/universal-downloader


Save downloader.py (copy from above).

Create .env (optional for Telegram):

API_ID=123456
API_HASH=abcdef...


Install dependencies:

python -m pip install --upgrade pip
pip install yt-dlp telethon python-dotenv
# On Termux: pkg install ffmpeg


Run:

python downloader.py
