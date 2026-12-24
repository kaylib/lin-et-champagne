"""Generate Lin et Champagne from a single palette. Run from repository root."""
import json
from pathlib import Path
import extras

name = 'Lin et Champagne'
paper, linen, panel, ink, muted = '#F7F5F0','#F5F3EE','#EBE8E1','#343B39','#636760'
sage, gold, selection, edge = '#386358','#805D34','#D5E3DB','#D2CCC0'
red, blue, plum, teal = '#993E36','#336482','#805477','#236663'
ansi = [ink,red,sage,gold,blue,plum,teal,'#DDD9D0']
bright = ['#505653','#A04437','#406C48','#88582A','#346787','#875678','#246561',paper]

def light(c):
    channels = [v/255 for v in bytes.fromhex(c[1:])]
    return sum(w*(v/12.92 if v<=.04045 else ((v+.055)/1.055)**2.4)
               for w,v in zip((.2126,.7152,.0722),channels))
for fg in ansi[:7]+bright[:7]+[muted]:
    assert (light(panel)+.05)/(light(fg)+.05)>=4.5, fg

def write(path, data):
    if isinstance(data,dict):
        data=json.dumps(data,indent=2,ensure_ascii=False)+'\n'
    Path(path).write_text(data,encoding='utf8')

def section(key, **entries):
    def value(v):
        return ','.join(map(str,bytes.fromhex(v[1:]))) if v.startswith('#') else v
    return f'[{key}]\n'+''.join(f'{k}={value(v)}\n' for k,v in entries.items())+'\n'

kde=section('General',Name=name,ColorScheme='LinEtChampagne',shadeSortColumn='true')
for key,bg in dict(Window=linen,View=paper,Button=panel,Selection=sage,
                   Tooltip=paper,Complementary=linen,Header=panel).items():
    selected=key=='Selection'
    roles=dict(Normal=ink,Inactive=muted,Active=sage,Link=blue,Visited=plum,
               Negative=red,Neutral=gold,Positive=sage)
    kde+=section('Colors:'+key, BackgroundNormal=bg,BackgroundAlternate=sage if selected else panel,
                 DecorationFocus=gold,DecorationHover=sage,
                 **{'Foreground'+k:paper if selected else v for k,v in roles.items()})
kde+=section('WM',activeBackground=panel,activeForeground=ink,inactiveBackground=linen,inactiveForeground=muted)
write('plasma/LinEtChampagne.colors',kde)
konsole=section('General',Description=name,Opacity='1',Blur='false')
for suffix,colors in [('',ansi),('Intense',bright),('Faint',ansi)]:
    for key,c in [('Background',paper),('Foreground',ink)]+list(zip(['Color'+str(i) for i in range(8)],colors)):
        konsole+=section(key+suffix,Color=c)
write('konsole/LinEtChampagne.colorscheme',konsole)

fish='# Session colours\n'
for key,c in dict(normal=ink,command=sage,param=ink,quote=sage,redirection=blue,
                  operator=plum,error=red,comment=muted,escape=gold,end=gold,
                  keyword=plum,autosuggestion=muted,cwd=sage).items():
    fish+=f'set -g fish_color_{key} {c[1:]}\n'
write('fish/lin.fish',"status is-interactive; or return\n"+fish+"""set -g fish_color_selection --background=D5E3DB
function fish_prompt
    set -l last_status $status
    set_color 386358
    printf '%s' (prompt_pwd)
    set_color 805D34
    fish_git_prompt ' (%s)'
    if test $last_status -ne 0
        set_color 993E36
        printf ' [exit %s]' $last_status
    end
    printf '\\n❯ '
    set_color normal
end
""".replace('D5E3DB',selection[1:]).replace('386358',sage[1:]).replace('805D34',gold[1:]).replace('993E36',red[1:]))
version='0.2.0'
extras.firefox(dict(frame=panel,tab_background_text=ink,tab_selected=linen,
    tab_text=ink,tab_line=gold,toolbar=linen,toolbar_text=ink,toolbar_field=paper,
    toolbar_field_text=ink,toolbar_field_border=edge,toolbar_field_focus=paper,
    toolbar_field_text_focus=ink,icons=sage,popup=paper,popup_text=ink,
    sidebar=linen,sidebar_text=ink,sidebar_highlight=selection,sidebar_highlight_text=ink,
    ntp_background=paper,ntp_text=ink,button_background_hover=selection))
write('vscode/package.json',dict(name='lin-et-champagne',displayName=name,version=version,
    publisher='local-preview',engines={'vscode':'^1.85.0'},categories=['Themes'],
    contributes=dict(themes=[dict(label=name,uiTheme='vs',path='./themes/lin.json')])))
colors={}
for c,keys in [
    (paper,'editor.background terminal.background tab.activeBackground input.background button.foreground statusBar.foreground'),
    (linen,'sideBar.background titleBar.activeBackground editor.lineHighlightBackground'),
    (panel,'activityBar.background editorGroupHeader.tabsBackground tab.inactiveBackground panel.background'),
    (ink,'foreground editor.foreground terminal.foreground sideBar.foreground titleBar.activeForeground list.activeSelectionForeground'),
    (sage,'activityBar.foreground statusBar.background button.background editorCursor.foreground'),
    (gold,'focusBorder tab.activeBorderTop activityBar.activeBorder'),
    (selection,'editor.selectionBackground list.activeSelectionBackground terminal.selectionBackground'),
    (muted,'editorLineNumber.foreground descriptionForeground'),(edge,'sideBar.border panel.border')]:
    colors.update(dict.fromkeys(keys.split(),c))
for i,k in enumerate('Black Red Green Yellow Blue Magenta Cyan White'.split()):
    colors['terminal.ansi'+k]=ansi[i]
    colors['terminal.ansiBright'+k]=bright[i]
write('vscode/themes/lin.json',dict(name=name,type='light',colors=colors,
    tokenColors=[dict(scope=s.split(),settings=dict(foreground=c)) for s,c in [
    ('comment',muted),('string',sage),('keyword storage',plum),('constant.numeric',gold),
    ('entity.name.function support.function',blue),('entity.name.type',teal)]]))
import grafik
extras.panel()
extras.cursors()
