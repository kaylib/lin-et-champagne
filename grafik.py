from pathlib import Path
I=Path('icons/places')
A=Path('aurorae/LinEtChampagne')
for p in (I,A):p.mkdir(parents=True,exist_ok=True)
def svg(p,w,h,s):
    p.write_text(f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">{s}</svg>\n')
(I.parent/'index.theme').write_text("""[Icon Theme]
Name=Lin et Champagne
Comment=Salbei
Inherits=breeze,hicolor
Directories=places,mimetypes

[mimetypes]
Size=48
Type=Scalable
MinSize=16
MaxSize=512
Context=MimeTypes

[places]
Size=48
Type=Scalable
MinSize=16
MaxSize=512
Context=Places
""")
folders={'folder':'','folder-open':'','folder-documents':'M24 24h11l6 6v14H24z M35 24v7h6',
'folder-download':'M32 23v15m-6-6 6 6 6-6M22 40v4h20v-4',
'folder-pictures':'M20 25h24v18H20z M20 40l8-8 7 7 4-4 5 5 M37 29h1',
'folder-videos':'M21 25h22v18H21z M30 30l6 4-6 4z',
'folder-music':'M29 40V26l12-3v14m-12 3a3 3 0 1 1-3-3h3m12 0a3 3 0 1 1-3-3h3',
'folder-desktop':'M20 24h24v16H20z M32 40v5m-6 0h12',
'folder-development':'M26 28l-6 6 6 6m12-12 6 6-6 6m-3-16-6 20',
'user-home':'M20 34l12-11 12 11m-20-3v13h16V31',
'folder-publicshare':'M32 34a5 5 0 1 1 .01 0M22 44q1-8 10-8t10 8',
'folder-templates':'M22 43h20V24zM34 43v-4m4 4v-3'}
for name,d in folders.items():
    svg(I/(name+'.svg'),64,64,f"""<defs><linearGradient id="sage" x2="0" y2="1"><stop stop-color="#899777"/><stop offset="1" stop-color="#657555"/></linearGradient></defs>
<path fill="#536348" d="M4 51V13q0-4 4-4h14q3 0 5 3l3 3h26q4 0 4 4v32q0 4-4 4H8q-4 0-4-4Z"/>
<rect x="7" y="17" width="50" height="22" rx="2" fill="#ede5d4"/>
<rect x="3" y="19" width="58" height="36" rx="4" fill="url(#sage)"/>
<path fill="none" stroke="#fff9ed" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" transform="translate(0 3)" d="{d or 'M0 0'}"/>""")
(A/'metadata.desktop').write_text("""[Desktop Entry]
Name=Lin et Champagne
Type=Service
X-KDE-PluginInfo-Name=LinEtChampagne
X-KDE-PluginInfo-Version=0.2.0
""")
(A/'LinEtChampagnerc').write_text("""[General]
ActiveTextColor=52,59,57,255
InactiveTextColor=99,103,96,255
UseTextShadow=false
TitleAlignment=Left

[Layout]
BorderLeft=4
BorderRight=4
BorderBottom=4
TitleEdgeTop=4
TitleEdgeBottom=4
TitleEdgeLeft=6
TitleEdgeRight=6
TitleHeight=24
ButtonWidth=24
ButtonHeight=24
ButtonSpacing=3
ButtonMarginTop=0
""")
s=''
for off,prefix,color in [(0,'decoration','#F5F3EE'),(48,'decoration-inactive','#EBE8E1')]:
    for j,y in enumerate([0,4,36]):
        for i,x in enumerate([0,4,36]):
            key=['top','','bottom'][j]+['left','','right'][i] or 'center'
            corner={'topleft':'M0 4Q0 0 4 0V4Z','topright':'M0 0Q4 0 4 4H0Z','bottomleft':'M0 0Q0 4 4 4V0Z','bottomright':'M4 0Q4 4 0 4V0Z'}
            d=corner.get(key,f'M0 0H{32 if i==1 else 4}V{32 if j==1 else 4}H0Z')
            s+=f'<path id="{prefix}-{key}" transform="translate({x+off} {y})" fill="{color}" d="{d}"/>'
svg(A/'decoration.svg',88,40,s)
for name,d in dict(close='M7 7L17 17M7 17L17 7',minimize='M6 16H18',maximize='M7 7H17V17H7Z',restore='M6 10H14V18H6ZM10 8V6H18V14H16',keepabove='M6 15L12 9L18 15',keepbelow='M6 9L12 15L18 9',alldesktops='M12 6L18 12L12 18L6 12Z',shade='M6 7H18M8 15L12 11L16 15',help='M9 9C9 4 17 5 15 10L12 13V14M12 18v.1').items():
    s=''
    for i,state in enumerate(['active','inactive','hover','pressed','hover-inactive','pressed-inactive']):
        bg=('#993E36' if name=='close' else '#386358') if i>=2 else 'none'
        fg=['#343B39','#636760'][i] if i<2 else '#fffaf0'
        s+=f'<g id="{state}-center" transform="translate({24*i} 0)"><rect width="24" height="24" rx="3" fill="{bg}"/><path d="{d}" stroke="{fg}" stroke-width="1.6" stroke-linecap="round" fill="none"/></g>'
    svg(A/(name+'.svg'),144,24,s)

mime=I.parent/'mimetypes'
mime.mkdir(exist_ok=True)
(mime/'inode-directory.svg').write_bytes((I/'folder.svg').read_bytes())
