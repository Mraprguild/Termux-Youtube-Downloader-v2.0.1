#!/usr/bin/env python3
"""Termux YouTube Downloader Pro 2.1.0."""
import json
import os
import shutil
import subprocess
import sys
import neon
import queue
import threading
from pathlib import Path
from datetime import datetime, timezone

HOME = Path.home()
STATE = HOME / '.config' / 'ytd-pro'
DEFAULT = {'directory': str(HOME / 'storage' / 'downloads' / 'YTD-Pro'), 'fragments': 4, 'subtitles': False, 'languages': 'en.*,ta.*', 'archive': False}
QUALITY = {'1': 4320, '2': 2160, '3': 1440, '4': 1080, '5': 720, '6': 480}
AUDIO = {'1': 'mp3', '2': 'flac', '3': 'wav', '4': 'm4a', '5': 'opus'}

def load():
    try:
        data = json.loads((STATE / 'settings.json').read_text())
        return {**DEFAULT, **data} if isinstance(data, dict) else DEFAULT.copy()
    except (OSError, ValueError):
        return DEFAULT.copy()

def save(cfg):
    STATE.mkdir(parents=True, exist_ok=True)
    tmp = STATE / 'settings.tmp'
    tmp.write_text(json.dumps(cfg, indent=2))
    tmp.replace(STATE / 'settings.json')

def valid_url(url):
    from urllib.parse import urlsplit
    try:
        p = urlsplit(url)
        return p.scheme in ('http', 'https') and bool(p.hostname) and not any(c.isspace() for c in url)
    except ValueError:
        return False

def engine():
    standalone = HOME / ".local/share/ytd-pro/yt-dlp"
    return [sys.executable, str(standalone)] if standalone.is_file() else [sys.executable, "-m", "yt_dlp"]

def base(cfg):
    dest = Path(cfg['directory']).expanduser()
    dest.mkdir(parents=True, exist_ok=True)
    STATE.mkdir(parents=True, exist_ok=True)
    args = engine() + ['--ignore-config', '--continue', '--no-overwrites', '--retries', '10', '--fragment-retries', '10', '--concurrent-fragments', str(max(1,min(16,int(cfg['fragments'])))), '--newline', '--progress', '--color', 'never', '--progress-template', 'download:YTD_PROGRESS|%(progress._percent_str)s|%(progress._speed_str)s|%(progress._eta_str)s', '--embed-metadata', '--embed-thumbnail', '-P', str(dest), '-o', '%(title).150B [%(id)s].%(ext)s']
    if shutil.which('deno'):
        args += ['--js-runtimes', 'deno']
    if cfg['archive']:
        args += ['--download-archive', str(STATE / 'archive.txt')]
    if cfg['subtitles']:
        args += ['--write-subs', '--write-auto-subs', '--sub-langs', cfg['languages']]
    return args

def video_args(height=None, hdr=False, audio_id=None):
    limit = f'[height<={height}]' if height else ''
    audio = audio_id or 'ba'
    fmt = f'bv{limit}+{audio}/b{limit}' if not audio_id else f'bv{limit}+{audio}'
    args = ['-f', fmt, '--merge-output-format', 'mkv']
    if hdr:
        args += ['-S', 'hdr:12,fps,res']
    return args

def live_download(args):
    """Stream real yt-dlp output; animate only while waiting for output."""
    proc = subprocess.Popen(args, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                            text=True, errors='replace', bufsize=1)
    events = queue.Queue()
    def reader():
        try:
            for line in proc.stdout: events.put(line)
        finally: events.put(None)
    thread = threading.Thread(target=reader, daemon=True)
    thread.start()
    frame = 0
    seen_progress = False
    try:
        while True:
            try: line = events.get(timeout=.15)
            except queue.Empty:
                if neon.animated() and not seen_progress:
                    print('\r\033[K'+neon.paint('|/-\\'[frame%4]+' Waiting for media engine','96'),end='',flush=True)
                    frame += 1
                continue
            if line is None: break
            if neon.render_progress(line):
                seen_progress = True
            else:
                if neon.active(): print('\r\033[K',end='')
                print(line.rstrip(),flush=True)
                seen_progress = False
        if neon.active(): print()
        return proc.wait()
    except KeyboardInterrupt:
        if proc.poll() is None:
            proc.terminate()
            try: proc.wait(timeout=5)
            except subprocess.TimeoutExpired: proc.kill(); proc.wait()
        raise
    finally:
        proc.stdout.close()

def run_download(cfg, urls, opts, playlist=False):
    urls = [u.strip() for u in urls if valid_url(u.strip())]
    if not urls:
        print('No valid HTTP(S) URLs.'); return
    for url in urls:
        job = {'url': url, 'options': opts, 'playlist': playlist, 'time': datetime.now(timezone.utc).isoformat()}
        try:
            args = base(cfg) + opts + ['--yes-playlist' if playlist else '--no-playlist', '--', url]
            code = live_download(args)
        except KeyboardInterrupt:
            code = 130
        except OSError as e:
            print(e); code = 1
        job['exit_code'] = code
        STATE.mkdir(parents=True, exist_ok=True)
        with (STATE / 'history.jsonl').open('a') as f:
            f.write(json.dumps(job) + '\n')
        print(neon.paint('✓ Completed' if code == 0 else f'Not completed ({code}); use recovery menu.', '92' if code == 0 else '91'))
        if code == 130: break

def history():
    try:
        return [json.loads(x) for x in (STATE / 'history.jsonl').read_text().splitlines() if x.strip()]
    except (OSError, ValueError): return []

def inspect(url):
    if valid_url(url):
        subprocess.call(engine() + ['--ignore-config', '--no-playlist', '-F', '--', url])

def settings(cfg):
    print(json.dumps(cfg, indent=2))
    directory = input('Output directory (blank keeps current): ').strip()
    if directory: cfg['directory'] = directory
    fragments = input('Parallel fragments 1–16 (blank keeps current): ').strip()
    if fragments.isdigit() and 1 <= int(fragments) <= 16: cfg['fragments'] = int(fragments)
    for key in ('subtitles', 'archive'):
        v = input(f'{key} y/n (blank keeps current): ').lower().strip()
        if v in ('y','n'): cfg[key] = v == 'y'
    langs = input('Subtitle languages (blank keeps current): ').strip()
    if langs: cfg['languages'] = langs
    save(cfg)

def doctor():
    for name in ('ffmpeg','ffprobe','deno'):
        print(f'{name}: {shutil.which(name) or "missing"}')
    subprocess.call(engine() + ['--version'])
    if input('Repair/update dependencies? y/N: ').lower() == 'y':
        if shutil.which('pkg'):
            subprocess.call(['pkg','install','-y','python','python-pip','ffmpeg','curl'])
            subprocess.call(['pkg','install','-y','deno'])
        code = subprocess.call(['bash', str(HOME / '.local/share/ytd-pro/repair.sh')])
        print('Repair completed' if code == 0 else 'Repair failed; inspect the error above.')

def menu():
    cfg = load()
    neon.startup()
    while True:
        neon.menu(cfg)
        c = input(neon.paint('❯ Select your option: ', '1;92')).strip()
        if c == '0': return
        if c in ('1','2','3','4','5','6'):
            url = input('URL: ').strip()
            if not valid_url(url): print('Invalid URL'); continue
            opts = video_args()
            if c == '2':
                print('1 8K | 2 4K | 3 2K | 4 1080p | 5 720p | 6 480p')
                opts = video_args(QUALITY.get(input('Quality: '),1080))
            elif c == '3': opts = video_args(hdr=True)
            elif c == '4':
                print('1 MP3 | 2 FLAC | 3 WAV | 4 M4A | 5 OPUS')
                opts = ['-x','--audio-format', AUDIO.get(input('Format: '),'mp3'),'--audio-quality','0']
            elif c == '5':
                inspect(url)
                ids = input('Audio format ID(s), comma separated: ').strip().split(',')
                if not all(i.strip() and all(ch.isalnum() or ch in '-_.' for ch in i.strip()) for i in ids): print('Invalid format ID'); continue
                opts = video_args(audio_id='+'.join(i.strip() for i in ids)) + ['--audio-multistreams']
            run_download(cfg,[url],opts,c=='6')
        elif c == '7':
            try: run_download(cfg,Path(input('URL list file: ')).expanduser().read_text().splitlines(),video_args())
            except OSError as e: print(e)
        elif c == '8':
            jobs = history()[-20:]
            for i,j in enumerate(jobs,1): print(i,j['exit_code'],j['url'])
            n = input('Retry number or Enter: ')
            if n.isdigit() and 1 <= int(n) <= len(jobs):
                j=jobs[int(n)-1]; run_download(cfg,[j['url']],j['options'],j['playlist'])
        elif c == '9': settings(cfg)
        elif c == '10': doctor()

if __name__ == '__main__':
    try: menu()
    except (KeyboardInterrupt, EOFError): print('\nGoodbye.')
