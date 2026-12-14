<div align="center">

# 🎬 Termux-Youtube-Downloader-v2.0.1

![Animated title](https://readme-typing-svg.demolab.com?font=Fira+Code&weight=600&size=23&pause=1000&color=22D3EE&center=true&vCenter=true&width=440&lines=Termux+Downloader+Pro;Advanced+Media+Engine;8K+%7C+4K+%7C+HDR;Powered+by+yt-dlp+%2B+FFmpeg)

![Version](https://img.shields.io/badge/Version-2.0.1-22c55e?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Termux](https://img.shields.io/badge/Termux-Android-black?style=for-the-badge&logo=android)
![FFmpeg](https://img.shields.io/badge/FFmpeg-Media_Engine-007808?style=for-the-badge&logo=ffmpeg)
![yt-dlp](https://img.shields.io/badge/yt--dlp-Download_Engine-red?style=for-the-badge)

**Advanced terminal media downloader for Android.**

[Installation](#installation) • [Features](#features) • [Usage](#usage) • [Troubleshooting](#troubleshooting)

</div>

---

## Overview

Mraprguild Downloader Pro combines Python, yt-dlp and FFmpeg in an interactive Termux interface. Version 2.0.1 introduces a simpler dependency installer and an official standalone yt-dlp fallback. Download only media you own or have permission to download; no DRM bypass is provided.

## Features

| Feature | Details |
|---|---|
| Video quality | Best available, 8K, 4K, 1440p, 1080p, 720p, 480p ceilings |
| HDR / FPS | Preference for HDR and higher frame rates, subject to availability |
| Audio export | MP3, FLAC, WAV, M4A, Opus |
| Audio manager | List formats and select one or more audio format IDs |
| Media processing | FFmpeg merging into MKV when separate streams are downloaded |
| Batch and playlist | Sequential jobs from a URL list or playlist |
| Download progress | Native yt-dlp progress, speed and ETA |
| Parallel fragments | Configurable 1–16, default 4 |
| Recovery | Partial download continuation and retry history |
| Subtitles | Optional manual and automatic subtitles; English and Tamil by default |
| Metadata | Metadata and thumbnails where supported |
| Maintenance | Doctor, update and repair; optional Deno runtime |

## Requirements

- A maintained Termux release from [F-Droid](https://f-droid.org/packages/com.termux/) or [official GitHub releases](https://github.com/termux/termux-app/releases). Avoid mixing APKs from different signing sources.
- Internet connection, sufficient storage for downloads and temporary merge files.
- Python, python-pip, FFmpeg and curl; installed automatically by the installer. Deno is attempted but optional at installation time.

## Installation

### 1. Prepare Termux

Install Termux from one of the maintained sources above, open it and run:

```bash
pkg update -y && pkg upgrade -y
pkg install -y git unzip python python-pip ffmpeg curl
termux-setup-storage
```

Grant Android storage permission when prompted. Verify that `ls ~/storage/downloads` works before installing. Do not upgrade pip itself with pip on Termux.

### 2. Install from ZIP (recommended for v2.0.1)

Save `Termux-Youtube-Downloader-Pro-v2.0.1.zip` in Android Downloads, then run:

```bash
cd ~/storage/downloads
unzip -o Termux-Youtube-Downloader-Pro-v2.0.1.zip
cd Termux-Youtube-Downloader-Pro
bash install.sh
ytd
```

If using the documentation-updated ZIP, substitute its actual filename. Running through Bash avoids executable permission restrictions on shared Android storage.

### 3. Install from GitHub (after uploading this version)

```bash
git clone https://github.com/Mraprguild/Termux-Youtube-Downloader-v2.0.1.git
cd Termux-Youtube-Downloader-v2.0.1
bash install.sh
```

The GitHub URL is retained from the original README; its availability has not been verified. The repository must contain this version's `install.sh`, `repair.sh` and `ytd.py`. This package does not automatically publish to GitHub.

### 4. Verify installation

```bash
command -v ytd
python --version
ffmpeg -version
```

The installer copies the Python application and repair script into `~/.local/share/ytd-pro/` and creates the `ytd` launcher in `$PREFIX/bin`. Deno is optional; a failed Deno installation does not stop the installer.

### 5. Launch

```bash
ytd
```

Default output: `~/storage/downloads/YTD-Pro` (Android Download/YTD-Pro). If storage access fails, select option 9 and enter `~/YTD-Pro` instead.

## Installation engine

```mermaid
flowchart TD
 A[Install Termux dependencies] --> B[Install plain yt-dlp with pip]
 B --> C{Version check passes?}
 C -->|Yes| F[Install launcher]
 C -->|No| D[Fetch official Python zipapp]
 D --> E{Version check passes?}
 E -->|Yes| F
 E -->|No| G[Report error and stop]
 F --> H[Launch ytd]
```

## Usage

```text
╔══ MRAPRGUILD DOWNLOADER PRO v2.0.1 ══╗
1 Best video   2 Quality preset   3 HDR / high FPS
4 Audio export 5 Audio track / formats 6 Playlist
7 Batch file   8 History / recovery 9 Settings
10 Doctor / update  0 Exit
❯
```

| Menu | Instructions |
|---|---|
| 1 | Paste an authorized HTTP(S) video URL |
| 2 | Paste URL, choose quality 1–6 |
| 3 | Paste URL to prefer HDR and high FPS |
| 4 | Paste URL, choose audio format 1–5 |
| 5 | Paste URL, inspect format list, enter audio IDs separated by commas |
| 6 | Paste playlist URL; downloads best video per item |
| 7 | Enter path to a text file with one URL per line |
| 8 | View last 20 jobs; enter job number to retry |
| 9 | Configure output, fragments, subtitles, archive and languages |
| 10 | Inspect dependencies; enter y to repair/update |
| 0 | Exit |

### Step-by-step download workflow

1. Run `ytd` and select a menu number.
2. Paste an authorized HTTP(S) media URL when prompted.
3. Select the requested quality or audio format when applicable.
4. Wait for yt-dlp to download the streams and FFmpeg to finish merging or converting them.
5. Open Android Downloads → YTD-Pro to find the output. A successful job prints `Completed`; a failed job prints its exit code.

The progress display reports the current download, speed and estimated remaining time. Merging and audio conversion may continue after a stream reaches 100%.

### Quality presets (menu 2)

| Choice | Maximum height |
|---|---|
| 1 | 4320p (8K) |
| 2 | 2160p (4K) |
| 3 | 1440p (QHD) |
| 4 | 1080p |
| 5 | 720p |
| 6 | 480p |

These are ceilings, not guarantees. Lower quality may be selected when the requested resolution is unavailable.

### Audio export (menu 4)

1 = MP3, 2 = FLAC, 3 = WAV, 4 = M4A, 5 = Opus. FFmpeg handles conversion; lossless output cannot restore information lost in the original audio.

### Audio track selection (menu 5)

Enter the media URL to display the available formats. Identify the audio-only format IDs and enter one ID or several separated by commas. The application requests the best video stream together with the selected audio streams and merges them into MKV. Availability depends on the source; this does not create new language tracks or surround audio.

### Playlist downloads (menu 6)

Paste an authorized playlist URL. Items are processed by yt-dlp using the best-video selection. Progress is per stream or item, not an aggregate playlist percentage.

### Batch downloads

Create a file using `nano ~/urls.txt` (install nano if needed). Enter one authorized HTTP(S) media URL per line, save, then choose menu 7 and enter `~/urls.txt`. Jobs run sequentially.

## Settings and storage

| Setting | Default |
|---|---|
| Output | `~/storage/downloads/YTD-Pro` |
| Parallel fragments | 4 |
| Subtitles | Off |
| Subtitle languages | `en.*,ta.*` |
| Download archive | Off |

Configuration: `~/.config/ytd-pro/settings.json`. History: `~/.config/ytd-pro/history.jsonl`. Optional archive: `~/.config/ytd-pro/archive.txt`. History contains source URLs; keep it private. Keep output and settings unchanged when resuming partial files. Archive may skip an already downloaded ID even when quality changes.

### Configure and recover downloads

Choose menu 9 to edit settings. Press Enter to retain an existing value. Set fragments to a value between 1 and 16; higher values can increase resource use and are not a guaranteed speed improvement. Enable subtitles or the download archive with `y`, or disable with `n`.

Choose menu 8 to display the last 20 recorded jobs and enter the displayed number to retry. A retry uses the saved URL and format options with current settings. Keep the original destination and partial files to allow continuation.

## Troubleshooting

### yt-dlp installation failed

```bash
pkg update -y
pkg install -y python python-pip ffmpeg curl
bash repair.sh
```

Run this from the extracted project directory. The repair script first tries `python -m pip install --no-cache-dir -U yt-dlp`. If that fails, it downloads the official platform-independent Python zipapp and verifies its version before installing it. The application automatically chooses the standalone file when present.

Verify the active engine with menu 10, or manually:

```bash
if [ -f "$HOME/.local/share/ytd-pro/yt-dlp" ]; then
  python "$HOME/.local/share/ytd-pro/yt-dlp" --version
else
  python -m yt_dlp --version
fi
```

| Problem | Action |
|---|---|
| Package repository unavailable | Run `termux-change-repo`, choose a working mirror, then `pkg update` |
| No module named yt_dlp | Run `bash repair.sh`; check the standalone fallback too |
| Failed building wheel | Use the plain package or zipapp fallback, not optional native dependency bundles |
| ytd command not found | Re-run `bash install.sh`; check `command -v ytd` |
| FFmpeg missing | `pkg install ffmpeg` |
| Permission denied | Grant storage permission or change output to a home directory |
| Missing formats / challenge error | Update yt-dlp, check Deno and consult the EJS guide below |
| Interrupted download | Menu 8 to retry; keep output and settings unchanged |
| Not enough storage | Free space for both streams and merged output |

YouTube extraction may require a supported JavaScript runtime and additional EJS components. See the [official EJS guide](https://github.com/yt-dlp/yt-dlp/wiki/EJS). Installing Deno alone does not guarantee extraction. Some sources may require authorized authentication; the menu does not expose cookie settings.

## Update

Choose menu 10 and answer `y` to update dependencies. To update application source, extract the newer release and run `bash install.sh` again. Existing settings and history are retained.

### Manual repair after installation

```bash
bash "$HOME/.local/share/ytd-pro/repair.sh"
```

If repair fails, retain the exact error message and check network connectivity and the Termux package mirror. Do not remove your download history or partial media files just to repair yt-dlp.

## Project structure

```text
Termux-Youtube-Downloader-Pro/
├── .github/workflows/ci.yml
├── tests/test_ytd.py
├── .gitignore
├── install.sh
├── repair.sh
├── ytd.py
└── README.md
```

## Frequently asked questions

**Does 8K always download?** No. The selected quality is a maximum height; the source must offer that resolution.

**Does the app require root?** No root operation is used by the supplied installer.

**Why is the output MKV?** Separate video and audio streams are merged using the configured MKV merge format. A source downloaded as a single stream may retain its original container.

**Can I use the app without Deno?** Installation can succeed without Deno, but some YouTube extraction features may require a supported JavaScript runtime and EJS components.

**Is duplicate prevention enabled?** Existing files are not overwritten. The optional download archive is disabled by default and can be enabled in menu 9.

## Development and testing

```bash
python -m unittest discover -s tests
python -m py_compile ytd.py
bash -n install.sh repair.sh
```

GitHub Actions runs unit tests and checks installer syntax. Live Android installation and live YouTube downloads have not been verified. Download speed depends on network, source and device; parallel fragments do not guarantee faster downloads. HDR, audio tracks and codecs depend on source availability and player compatibility.

## Credits and support

- Developer: [Mraprguild](https://github.com/Mraprguild)
- Engines: [yt-dlp](https://github.com/yt-dlp/yt-dlp), [FFmpeg](https://ffmpeg.org/), [Termux](https://termux.dev/), [Deno](https://deno.com/)
- Report problems through [GitHub Issues](https://github.com/Mraprguild/Termux-Youtube-Downloader/issues), including the exact error and engine version. Remove private URLs or credentials from logs.
- Third-party components retain their own licenses. This package does not include a project LICENSE file; no new license is asserted here.

<div align="center">

**Made by Mraprguild · Advanced Media Download Engine**

⭐ Star the repository if you find it useful.

</div>

## License and copyright

Copyright (c) 2026 **MRAPRGUILD**. Original MRAPRGUILD-owned project code and documentation are provided under the [MIT License](LICENSE) (SPDX: MIT).

The project uses **yt-dlp**, **FFmpeg** and other third-party tools, which remain subject to their own licenses; this repository's MIT license does not relicense those tools. Users must respect applicable media rights and platform terms.
