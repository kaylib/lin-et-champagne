"""Install per user. No network, root privileges or browser profile access."""
import json, hashlib, tempfile, argparse, os, shutil, subprocess, sys
from pathlib import Path
from datetime import datetime
p=argparse.ArgumentParser()
p.add_argument('--apply',action='store_true',help='Plasma und Konsole umstellen')
p.add_argument('--dry-run',action='store_true')
p.add_argument('--test-home',type=Path,help='Nur Dateien in einem Testverzeichnis installieren')
p.add_argument('--repair-buttons',action='store_true',help='Nur Aurorae-Symbole aus 0.2.0 ersetzen')
p.add_argument('--repair-folders',action='store_true',help='Dolphin-Ordnersymbole aktualisieren')
p.add_argument('--update',action='store_true',help='Bekannte Versionen aus lokalem Paket aktualisieren')
p.add_argument('--extras',action='store_true',help='Plasma-Stil und Zeiger aktivieren')
p.add_argument('--uninstall',action='store_true',help='Unveränderte Theme-Dateien in Sicherung verschieben')
args=p.parse_args()
if sum((args.repair_buttons,args.repair_folders,args.apply or args.extras or args.update,args.uninstall))>1:p.error('Reparatur separat ausführen')
if args.test_home and (args.apply or args.extras):p.error('Kein --apply im Testverzeichnis')
if not args.test_home and os.geteuid()==0:p.error('Bitte ohne sudo ausführen')
base=Path(__file__).resolve().parent
home=(args.test_home or Path.home()).absolute()
def xdg(key,default):
    return Path(os.environ.get(key) or default) if not args.test_home else default
data=xdg('XDG_DATA_HOME',home/'.local/share')
config=xdg('XDG_CONFIG_HOME',home/'.config')
theme='LinEtChampagne'
root=data/theme
def safe(path):
    if not path.is_absolute() or '..' in path.parts or any(t.is_symlink() for t in (path,*path.parents)):
        sys.exit(f'Unsicherer Zielpfad: {path}')
for path in (home,config,data,root):safe(path)
if args.repair_buttons or args.repair_folders:
    import hashlib, tempfile
    legacy={'alldesktops.svg': '6986dd35a3714d3537fec5a5f3895381444d62d47d0c1cde37fc4a61c34e2589', 'close.svg': 'af7ee3b12a8cb5650464965ecb20bf9f5d7ba8c728c98e1704db80af159ac199', 'help.svg': 'ec4a48c35d11cec6cad9906c5a004b87dfea083a5af5f8ee72e3175a5958d226', 'keepabove.svg': '9e95049691c0e7dada32d09b8f9ff64151fe6d70e3072470b398fe42d64dc862', 'keepbelow.svg': '3b4ef0d43ba9954e69ebf46284a624ca35c70e927e62b18613a2f8fd3518b5f3', 'maximize.svg': '290e16ec600b363ac60b0cd7aab263b7c5a866176caa06e5735f9d913d0d3632', 'minimize.svg': '353ed90df6d3ec0ab3fa798a6ef434679ab3de0b49c8d1b2ce41cca49b02ceac', 'restore.svg': 'ed066be647c7325582df95a0a129af3bde2900fddce97213b5969d978dcc9ef2', 'shade.svg': '64fe0e0a645624c2a7bac36c51334a94dd0a9e7602d9ee0329db7e9fb3fe6250'}
    folder=data/'aurorae/themes'/theme
    source=base/'aurorae'/theme
    if args.repair_folders:
        folder=data/'icons'/theme
        source=base/'icons'
        legacy={'mimetypes/inode-directory.svg':None,'index.theme':'e38bf5ea34ed93b26109d4d5d07fa61b4f48699c537e34b04b424468a19806c3'}
    if folder.is_symlink() or not (folder/('index.theme' if args.repair_folders else 'decoration.svg')).is_file():sys.exit(f'Keine Installation in {folder}')
    changes={}
    for name,digest in legacy.items():
        dest=folder/name
        safe(dest)
        new=(source/name).read_bytes()
        if args.repair_buttons and b'id="active-center"' not in new:sys.exit(f'Ungültige Quelle: {name}')
        if dest.parent.is_symlink() or dest.is_symlink():sys.exit(f'Symbolischer Link: {dest}')
        if dest.exists():
            current=dest.read_bytes()
            if current==new:continue
            if hashlib.sha256(current).hexdigest()!=digest:
                sys.exit(f'Eigene Änderung erkannt, Reparatur abgebrochen: {dest}')
        changes[dest]=new
    for dest,new in changes.items():
        print(dest)
        if args.dry_run:continue
        dest.parent.mkdir(exist_ok=True)
        with tempfile.NamedTemporaryFile(dir=dest.parent,delete=False) as tmp:
            tmp.write(new)
        os.replace(tmp.name,dest)
    print(len(changes),'Dateien geplant' if args.dry_run else 'Dateien aktualisiert')
    sys.exit()
files={}
def add(src,dest):
    src=base/src
    if src.is_dir():
        for f in src.rglob('*'):
            if f.is_file():files[dest/f.relative_to(src)]=f
    else:files[dest]=src
add('plasma/LinEtChampagne.colors',data/'color-schemes/LinEtChampagne.colors')
add('aurorae',data/'aurorae/themes')
add('icons',data/'icons'/theme)
add('konsole',data/'konsole')
add('Lin.png',root/'Lin.png')
add('firefox',root/'firefox')
add('fish/lin.fish',config/'fish/conf.d/lin-et-champagne.fish')
add('vscode',home/'.vscode/extensions/local-preview.lin-et-champagne-0.2.0')
add('panel',data/'plasma/desktoptheme'/theme)
add('cursor',data/'icons/LinEtChampagneCursor')
legacy=json.loads((base/'legacy.json').read_text())
ledger=root/'installed.json'
safe(ledger)
record=json.loads(ledger.read_text()) if ledger.exists() else {}
def digest(content):return hashlib.sha256(content).hexdigest()
def replace(dst,content):
    dst.parent.mkdir(parents=True,exist_ok=True)
    with tempfile.NamedTemporaryFile(dir=dst.parent,delete=False) as out:
        out.write(content)
    os.replace(out.name,dst)

# The list of destinations always comes from this package, never from a saved path.
plan=[]
for dst,src in files.items():
    safe(dst)
    key=src.relative_to(base).as_posix()
    new=src.read_bytes()
    present=dst.exists()
    current=dst.read_bytes() if present else None
    known=present and (digest(current) in legacy.get(key,[]) or digest(current)==record.get(key))
    if args.uninstall:
        if present and known:plan.append((dst,key,current,None))
        elif present:print('Bleibt erhalten:',dst)
        continue
    if present and current!=new and not known:
        sys.exit(f'Eigene Änderung, keine Installation: {dst}')
    if current!=new:
        plan.append((dst,key,current,new))
    if known or not present:record[key]=digest(new)
if (args.apply or args.extras) and not args.dry_run:
    tools=['kwriteconfig6']
    if args.apply:tools+=['plasma-apply-colorscheme','plasma-apply-wallpaperimage','fish']
    for tool in tools:
        if not shutil.which(tool):p.error('Fehlt: '+tool)
    if os.getenv('KDE_SESSION_VERSION')!='6':p.error('Bitte in Plasma 6 ausführen')
backup=root/'backup'/datetime.now().strftime('%Y%m%d-%H%M%S-%f')
safe(backup)
for dst,key,current,new in plan:
    print('Entfernen' if args.uninstall else 'Aktualisieren' if current is not None else 'Anlegen',dst)
    if args.dry_run:continue
    if current is not None:
        if dst.read_bytes()!=current:sys.exit(f'Zwischenzeitlich geändert: {dst}')
        copy=backup/'files'/key
        copy.parent.mkdir(parents=True,exist_ok=True)
        with copy.open('xb') as f:f.write(current)
    if args.uninstall:
        dst.unlink()
        record.pop(key,None)
    elif current is None:
        dst.parent.mkdir(parents=True,exist_ok=True)
        with dst.open('xb') as f:f.write(new)
    else:replace(dst,new)
if args.dry_run:sys.exit()
if args.uninstall:
    if ledger.exists():replace(ledger,json.dumps(record,indent=2).encode())
    if backup.exists():print('Dateisicherung:',backup)
    sys.exit()
replace(ledger,json.dumps(record,indent=2).encode())
print(len(plan),'Dateien installiert oder aktualisiert.')
if backup.exists():print('Dateisicherung:',backup)
if args.apply or args.extras:
    backup.mkdir(parents=True,exist_ok=True)
    for name in ['kdeglobals','kwinrc','konsolerc','plasma-org.kde.plasma.desktop-appletsrc','plasmarc','kcminputrc']:
        safe(config/name)
        if (config/name).is_file():shutil.copy2(config/name,backup/name)
    print('Sicherung vorhandener Einstellungen:',backup)
    def run(*cmd):subprocess.run(cmd,check=True)
    def setkey(file,group,key,val):
        run('kwriteconfig6','--file',file,'--group',group,'--key',key,val)
    if args.apply:
        run('plasma-apply-colorscheme',theme)
        setkey('kdeglobals','Icons','Theme',theme)
        setkey('kwinrc','org.kde.kdecoration2','library','org.kde.kwin.aurorae')
        setkey('kwinrc','org.kde.kdecoration2','theme','__aurorae__svg__'+theme)
        setkey('konsolerc','Desktop Entry','DefaultProfile',theme+'.profile')
        run('plasma-apply-wallpaperimage',str(root/'Lin.png'))
    if args.extras or args.apply:
        setkey('plasmarc','Theme','name',theme)
        setkey('kcminputrc','Mouse','cursorTheme','LinEtChampagneCursor')
    print('Bitte ab- und wieder anmelden.')
print('VS Code neu starten und Farbdesign Lin et Champagne wählen.')
print('Firefox → about:debugging#/runtime/this-firefox → temporär laden:',root/'firefox/manifest.json')
