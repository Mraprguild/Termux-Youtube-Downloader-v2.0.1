# Mraprguild Termux YouTube Downloader Pro v2.0.1

Interactive Android Termux downloader powered by yt-dlp and FFmpeg. Download only media you own or are authorized to download.

## Install
Use a current Termux release. Extract this ZIP, enter its directory, and run `bash install.sh`. Grant storage permission when prompted. Launch with `ytd`. If shared storage is unavailable, change the output directory in Settings to a directory under your home folder.

## Features
- Best available video or resolution ceilings from 480p to 8K; HDR/high FPS preference.
- MKV merging; selectable audio format IDs, including multiple audio tracks when available.
- MP3, FLAC, WAV, M4A and Opus export; metadata and thumbnails where supported.
- Playlist and batch downloads (one HTTP(S) URL per line in a text file).
- Native yt-dlp progress, speed and ETA; configurable concurrent fragments (1–16).
- Partial download resume, history and retry, optional archive and subtitles.
- Dependency diagnostics and update menu; optional Deno runtime.

## Limitations
Resolution, HDR, languages and audio codecs depend on the source. Converting lossy audio to FLAC does not restore quality. Parallel fragments do not guarantee higher speed. Some YouTube downloads require additional supported challenge components, authentication or runtime setup; consult https://github.com/yt-dlp/yt-dlp/wiki/EJS. No DRM bypass. MKV playback requires a compatible player. Recovery uses the current output directory and settings; keep them unchanged to resume partial files. History stores URLs locally in ~/.config/ytd-pro/history.jsonl. Archive can skip previously downloaded IDs even with different quality settings. Thumbnail embedding depends on container support. No live Android or network download testing was performed in the build environment.

## Update
Run menu option 10 to update yt-dlp and repair dependencies. Re-run install.sh to update application code.

## Development
`python -m unittest discover -s tests` and `bash -n install.sh`.

## Installation repair
The installer uses system Python and plain yt-dlp, with an official standalone Python zipapp fallback if pip fails. No pip self-upgrade or optional native dependency bundle is required. Re-run `bash install.sh` to repair an older installation. Deno is optional for installation but YouTube extraction may require a supported runtime and EJS components.
