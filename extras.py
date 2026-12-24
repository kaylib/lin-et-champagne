"""Generate panel, Firefox theme and Xcursor files from project artwork."""
from pathlib import Path
import io,json,struct,subprocess
from PIL import Image
from zipfile import ZipFile,ZipInfo,ZIP_DEFLATED

def save(path,data):
    p=Path(path)
    p.parent.mkdir(parents=True,exist_ok=True)
    p.write_text(data if isinstance(data,str) else json.dumps(data,indent=2)+'\n')

def firefox(colors):
    colors.update(frame_inactive='#EBE8E1',icons_attention='#805D34',
        toolbar_field_border_focus='#386358',toolbar_field_highlight='#386358',
        toolbar_field_highlight_text='#F7F5F0',popup_border='#D2CCC0',
        popup_highlight='#D5E3DB',popup_highlight_text='#343B39',
        sidebar_border='#D2CCC0',button_background_active='#C4D8CF',
        tab_loading='#386358',toolbar_bottom_separator='#D2CCC0',
        toolbar_top_separator='#D2CCC0')
    save('firefox/manifest.json',dict(manifest_version=2,name='Lin et Champagne',version='0.3.0',
        description='Leinen, Salbei und Bronze für Firefox.',
        theme=dict(colors=colors,properties=dict(color_scheme='light'))))
    Path('dist').mkdir(exist_ok=True)
    with ZipFile('dist/lin-firefox.zip','w') as archive:
        archive.writestr(ZipInfo('manifest.json'),Path('firefox/manifest.json').read_bytes())

def panel():
    save('panel/metadata.json',dict(KPlugin=dict(Id='LinEtChampagne',Name='Lin et Champagne',Version='0.3.0',Description='Leinen und Bronze')))
    save('panel/plasmarc','[Settings]\nFallbackTheme=default\n')
    nodes=[]
    for row,prefix in enumerate(['','floating-','north-','south-','east-','west-']):
        for j,y in enumerate([0,8,32]):
            for i,x in enumerate([0,8,32]):
                part=['top','','bottom'][j]+['left','','right'][i] or 'center'
                w,h=[8,24,8][i],[8,24,8][j]
                path=f'M0 0H{w}V{h}H0Z'
                if i!=1 and j!=1:
                    path=['M0 8Q0 0 8 0V8Z','M0 0Q8 0 8 8H0Z','M0 0Q0 8 8 8V0Z','M8 0Q8 8 0 8V0Z'][j+i//2]
                nodes.append(f'<path id="{prefix}{part}" transform="translate({x} {y+row*44})" d="{path}" fill="#F5F3EE" fill-opacity=".94"/>')
    save('panel/widgets/panel-background.svg','<svg xmlns="http://www.w3.org/2000/svg" width="40" height="264">'+''.join(nodes)+'</svg>')

def cursors():
    save('cursor/index.theme','[Icon Theme]\nName=Lin et Champagne\nInherits=breeze_cursors\n')
    designs=[
    ('left_ptr default arrow top_left_arrow',3,2,'M3 2L26 18L16 19L21 28L16 30L11 20L3 27Z'),
    ('pointer hand2 pointing_hand hand1',12,3,'M9 17V6Q12 0 15 6V13Q19 10 21 14Q27 12 27 19L24 29H11L3 18Q3 13 9 17Z'),
    ('text xterm ibeam',16,16,'M10 3H22V6H18V26H22V29H10V26H14V6H10Z'),
    ('crosshair cross',16,16,'M14 3H18V14H29V18H18V29H14V18H3V14H14Z'),
    ('move fleur all-scroll',16,16,'M16 1L22 8H18V14H24V10L31 16L24 22V18H18V24H22L16 31L10 24H14V18H8V22L1 16L8 10V14H14V8H10Z'),
    ('ew-resize size_hor sb_h_double_arrow col-resize',16,16,'M1 16L10 8V14H22V8L31 16L22 24V18H10V24Z'),
    ('ns-resize size_ver sb_v_double_arrow row-resize',16,16,'M16 1L24 10H18V22H24L16 31L8 22H14V10H8Z'),
    ('not-allowed forbidden',16,16,'M16 2A14 14 0 1 1 15.99 2ZM7 11L21 25A10.3 10.3 0 0 1 7 11ZM11 7L25 21A10.3 10.3 0 0 0 11 7Z')]
    sizes=[24,32,36,48,64]
    def pack(*n):return struct.pack('<'+'I'*len(n),*n)
    for names,x,y,d in designs:
        label=names.split()[0]
        accent='<path d="M6 8V20L11 16H17Z" fill="#D9BE93"/>' if label=='left_ptr' else ''
        svg=f'<svg xmlns="http://www.w3.org/2000/svg" width="32" height="32"><path d="{d}" fill-rule="evenodd" fill="#254F46" stroke="#FFFAEF" stroke-width="1.6" stroke-linejoin="round"/>{accent}</svg>'
        save(f'art/{label}.svg',svg)
        header=b'Xcur'+pack(16,65536,len(sizes))
        chunks=b''
        for n in sizes:
            png=subprocess.check_output(['rsvg-convert','-w',str(n)],input=svg.encode())
            raster=Image.open(io.BytesIO(png)).convert('RGBA')
            kind=0xfffd0002
            header+=pack(kind,n,16+12*len(sizes)+len(chunks))
            chunks+=pack(36,kind,n,1,n,n,round(x*n/32),round(y*n/32),0)
            chunks+=b''.join(bytes((b*a//255,g*a//255,r*a//255,a)) for r,g,b,a in raster.getdata())
        for key in names.split():
            out=Path('cursor/cursors')/key
            out.parent.mkdir(exist_ok=True)
            out.write_bytes(header+chunks)
