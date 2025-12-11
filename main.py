#!/usr/bin/env bash

# ==========================
#  Universal Downloader – Installer
#  Classic Old-School UI + Colors
# ==========================

# Colors
RED="\033[1;31m"
GREEN="\033[1;32m"
YELLOW="\033[1;33m"
BLUE="\033[1;34m"
CYAN="\033[1;36m"
RESET="\033[0m"

banner() {
echo -e "${CYAN}"
echo "==============================================="
echo "         UNIVERSAL MEDIA DOWNLOADER"
echo "         Termux Auto Installer Script"
echo "==============================================="
echo -e "${RESET}"
}

step() {
  echo -e "${GREEN}[✔]${RESET} $1"
}

warn() {
  echo -e "${YELLOW}[!]${RESET} $1"
}

error() {
  echo -e "${RED}[X] $1${RESET}"
}

banner

echo -e "${BLUE}Updating Termux Packages...${RESET}"
pkg update -y && pkg upgrade -y
step "Packages updated"

echo -e "${BLUE}Installing Python & Tools...${RESET}"
pkg install -y python git wget
step "Python and Tools Installed"

echo -e "${BLUE}Upgrading pip...${RESET}"
python -m pip install --upgrade pip setuptools wheel
step "pip upgraded"

echo -e "${BLUE}Installing yt-dlp...${RESET}"
pip install -U yt-dlp
step "yt-dlp Installed"

echo -e "${BLUE}Installing Telethon & dotenv...${RESET}"
pip install telethon python-dotenv
step "Telethon Installed"

echo -e "${BLUE}Installing FFmpeg...${RESET}"
pkg install -y ffmpeg
step "FFmpeg Installed"

# Create project directory
PROJECT_DIR="$HOME/universal-downloader"
mkdir -p "$PROJECT_DIR"
cd "$PROJECT_DIR"

step "Project directory created: $PROJECT_DIR"

echo -e "${CYAN}Writing downloader.py...${RESET}"

# ======================================================
#  DOWNLOADER.PY — FULL WORKING PYTHON FILE
# ======================================================

cat > downloader.py << 'PY'
import os
import re
import asyncio
from telethon import TelegramClient
from telethon.errors import SessionPasswordNeededError
from dotenv import load_dotenv

DOWNLOADS = "downloads"
os.makedirs(DOWNLOADS, exist_ok=True)

load_dotenv()

API_ID = os.getenv("API_ID")
API_HASH = os.getenv("API_HASH")


# ---------- YOUTUBE DOWNLOADER ----------
def youtube_downloader():
    print("\nEnter YouTube URLs (type 'end' to start):")
    links = []
    while True:
        url = input("URL: ").strip()
        if url.lower() == "end":
            break
        links.append(url)

    if not links:
        print("No URLs provided.")
        return

    print("\n1) Audio (MP3)\n2) Video (MP4)")
    choice = input("Choose format: ").strip()

    format_map = {
        "1": "bestaudio",
        "2": "bestvideo+bestaudio"
    }

    f = format_map.get(choice, "bestaudio")

    for url in links:
        print(f"\nDownloading: {url}\n")
        cmd = f'yt-dlp -o "{DOWNLOADS}/%(title)s.%(ext)s" -f "{f}" "{url}"'
        os.system(cmd)

    print("\nDownloads finished.\n")


# ---------- TELEGRAM DOWNLOADER ----------
async def telegram_downloader():
    print("\nTelegram Mode Enabled\n")

    if not API_ID or not API_HASH:
        print("API_ID / API_HASH not set in .env")
        API_ID = int(input("Enter API ID: "))
        API_HASH = input("Enter API HASH: ")

    client = TelegramClient("tg_session", API_ID, API_HASH)
    await client.start()

    print("\nPaste Telegram links (type 'end' to start):")
    links = []
    while True:
        url = input("TG Link: ").strip()
        if url.lower() == "end":
            break
        links.append(url)

    for link in links:
        print(f"Processing: {link}")

        # Range links: /100-110
        if "-" in link:
            base, rng = link.rsplit("/", 1)
            start, end = map(int, rng.split("-"))
            chat = base.replace("https://t.me/", "").replace("t.me/", "")

            for msg_id in range(start, end + 1):
                try:
                    msg = await client.get_messages(chat, ids=msg_id)
                    if msg and msg.media:
                        print(f"Downloading message {msg_id}...")
                        await msg.download_media(file=DOWNLOADS)
                except Exception as e:
                    print("Error:", e)
            continue

        # Single message
        try:
            match = re.findall(r"/(\d+)$", link)
            msg_id = int(match[0])
            chat = link.replace(f"/{msg_id}", "").replace("https://t.me/", "")

            msg = await client.get_messages(chat, ids=msg_id)
            if msg and msg.media:
                print("Downloading...")
                await msg.download_media(file=DOWNLOADS)
        except Exception as e:
            print("Failed:", e)

    print("\nTelegram downloads completed.\n")


# ---------- PREFLIGHT CHECKS ----------
def preflight():
    print("\nPRE-FLIGHT CHECKS\n")
    print("Checking tools...\n")

    tools = {
        "Python": "python --version",
        "pip": "pip --version",
        "yt-dlp": "yt-dlp --version",
        "ffmpeg": "ffmpeg -version"
    }

    for name, cmd in tools.items():
        print(f"[ {name} ]")
        os.system(cmd)
        print("")

    print("\nPreflight checks complete.\n")


# ---------- MAIN MENU ----------
def main():
    while True:
        print("""
==============================
   UNIVERSAL DOWNLOADER
==============================
1) YouTube Downloader
2) Telegram Downloader
3) Preflight Checks
4) Exit
""")
        choice = input("Choose an option: ")

        if choice == "1":
            youtube_downloader()
        elif choice == "2":
            asyncio.run(telegram_downloader())
        elif choice == "3":
            preflight()
        elif choice == "4":
            print("Bye!")
            break
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()
PY

step "downloader.py created"

echo -e "${CYAN}Writing .env sample...${RESET}"
cat > .env << 'ENV'
# Telegram API credentials (optional)
# API_ID=123456
# API_HASH=your_api_hash_here
ENV

step ".env created"

echo -e "${GREEN}"
echo "==============================================="
echo " INSTALLATION COMPLETE"
echo " Run the tool using:"
echo "        python downloader.py"
echo "==============================================="
echo -e "${RESET}"
