"""Offline smoke tests using disposable homes within dist/."""
import sys, subprocess, tempfile, zipfile, struct, json, hashlib
from pathlib import Path
from xml.etree import ElementTree as ET
Path('dist').mkdir(exist_ok=True)
for path in Path('cursor/cursors').iterdir():
    b=path.read_bytes()
    assert b[:4]==b'Xcur'
    for i,n in enumerate([24,32,36,48,64]):
        kind,size,pos=struct.unpack_from('<III',b,16+i*12)
        assert kind==0xfffd0002 and n==size
        header=struct.unpack_from('<9I',b,pos)
        assert header[:6]==(36,kind,n,1,n,n) and max(header[6:8])<n
        assert any(b[pos+39:pos+36+4*n*n:4])
for path in ('art','icons','aurorae','panel'):
    for svg in Path(path).rglob('*.svg'):ET.parse(svg)
for previous in [None,*sorted(Path('dist').glob('Lin-et-Champagne-0.2.*.zip'))]:
    with tempfile.TemporaryDirectory(dir='dist') as tmp:
        home=Path(tmp)/'home'
        def run(*args,script='install.py',ok=True):
            result=subprocess.run([sys.executable,script,'--test-home',home,*args],capture_output=True)
            assert (result.returncode==0)==ok,result.stderr
        if previous:
            # Use only data files from older packages. Never execute archive code.
            with zipfile.ZipFile(previous) as z:
                for key in json.loads(Path('legacy.json').read_text()):
                    path='Lin-et-Champagne/'+key
                    if path not in z.namelist():continue
                    folder,name=key.split('/',1) if '/' in key else (key,key)
                    prefix={'icons':'icons/LinEtChampagne','aurorae':'aurorae/themes','firefox':'LinEtChampagne/firefox','plasma':'color-schemes','konsole':'konsole','Lin.png':'LinEtChampagne'}
                    if folder=='fish':dest=home/'.config/fish/conf.d/lin-et-champagne.fish'
                    elif folder=='vscode':dest=home/'.vscode/extensions/local-preview.lin-et-champagne-0.2.0'/name
                    else:dest=home/'.local/share'/prefix[folder]/name
                    dest.parent.mkdir(parents=True,exist_ok=True)
                    dest.write_bytes(z.read(path))
        def snap():return {f:hashlib.sha256(f.read_bytes()).digest() for f in home.rglob('*') if f.is_file()}
        before=snap()
        run('--dry-run','--update')
        assert snap()==before
        run('--update')
        installed=snap()
        run('--update')
        assert snap()==installed
        data=home/'.local/share'
        assert (data/'LinEtChampagne/firefox/manifest.json').read_bytes()==Path('firefox/manifest.json').read_bytes()
        assert (data/'icons/LinEtChampagneCursor/cursors/default').is_file()
        custom=data/'konsole/LinEtChampagne.profile'
        custom.write_text('eigene Anpassung')
        before=snap()
        run('--update',ok=False)
        run('--uninstall','--dry-run')
        assert before==snap()
        run('--uninstall')
        assert custom.read_text()=='eigene Anpassung'
        assert not (data/'icons/LinEtChampagneCursor/cursors/default').exists()
        assert (data/'LinEtChampagne/backup').exists()
        print(previous or 'Neuinstallation','OK')
