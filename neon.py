"""Dependency-free terminal presentation."""
import os, sys, time, shutil, threading, re

def active():
    return sys.stdout.isatty() and os.environ.get('TERM') != 'dumb' and 'NO_COLOR' not in os.environ

def paint(text, code='92'):
    return f'\033[{code}m{text}\033[0m' if active() else str(text)

def animated():
    return active() and 'YTD_NO_ANIMATION' not in os.environ

def startup():
    if active(): print('\033[2J\033[H', end='')
    print(paint('  M R A P R G U I L D', '1;92'))
    print(paint('  DOWNLOADER PRO  /  v2.1.0', '1;96'))
    for label in ('Initializing interface', 'Loading media engine configuration', 'Ready'):
        if animated():
            for frame in '|/-\\':
                print('\r'+paint(frame+' '+label,'96'),end='',flush=True); time.sleep(.065)
            print('\r\033[K',end='')
        print(paint('[+] '+label))

def menu(cfg):
    width = min(54, max(24, shutil.get_terminal_size((54,24)).columns-1))
    print('\n'+paint('═'*width,'92'))
    print(paint(' MRAPRGUILD DOWNLOADER PRO','1;92'))
    print(paint(' v2.1.0  •  NEON EDITION','96'))
    print(paint('═'*width,'92'))
    print(paint(' FFmpeg: '+('READY' if shutil.which('ffmpeg') else 'MISSING')+' | Fragments: '+str(cfg['fragments']),'96'))
    print(paint(' MAIN MENU','1;96'))
    for i,label in enumerate(('Best quality video','Quality preset (8K / 4K / HD)','HDR / high FPS','Audio export','Audio track / formats','Playlist downloader','Batch file','History / recovery','Settings','Doctor / update'),1):
        print(' '+paint(f'[{i:02}]')+' '+label)
    print(' '+paint('[00]','91')+' Exit')
    print(paint('─'*width,'92'))

def progress(line):
    if not line.startswith('YTD_PROGRESS|'): return None
    fields=line.strip().split('|')
    if len(fields)!=4: return None
    try: pct=max(0,min(100,float(fields[1].strip().rstrip('%'))))
    except ValueError: pct=None
    n=max(8,min(24,shutil.get_terminal_size((80,24)).columns-34))
    done=int(n*pct/100) if pct is not None else 0
    bar=paint('█'*done,'92')+paint('░'*(n-done),'90')
    return f'{bar} {pct:.1f}%' if pct is not None else f'{bar} --%'

def render_progress(line):
    bar=progress(line)
    if bar is None: return False
    _,_,speed,eta=line.strip().split('|')
    print(('\r\033[K' if active() else '')+bar+'  '+speed.strip()+'  ETA '+eta.strip(),end='' if active() else '\n',flush=True)
    return True
