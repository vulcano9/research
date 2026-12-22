import os,re,html
base=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
W=os.path.join(base,'work'); S=os.path.join(base,'sources')
rd=lambda f:open(os.path.join(W,f),encoding='utf-8').read()

# URL-Karte: Frontmatter der .md, dazu Tabelle aus B für pdf/txt
urls={}
for f in sorted(os.listdir(S)):
    if f.endswith('.md'):
        h=open(os.path.join(S,f),errors='ignore').read(800)
        m=re.search(r'^url:\s*(\S+)',h,re.M)
        if m: urls[f]=m.group(1)
for line in rd('B_qualitaet_messen.md').splitlines():
    m=re.match(r'\|\s*([^|]+?)\s*\|\s*(https?://\S+)\s*\|\s*(.+?)\s*\|$',line)
    if m:
        for fn in re.findall(r'(B_[\w]+\.(?:pdf|txt))|,\s*(\.\w+)',m.group(3)):
            pass
        stem=re.findall(r'(B_\w+)\.(?:pdf|txt)',m.group(3))
        for st in stem:
            for ext in ('pdf','txt'):
                if os.path.exists(os.path.join(S,f'{st}.{ext}')): urls[f'{st}.{ext}']=m.group(2)
urls['D_weberwulff.pdf']=urls['D_weberwulff.txt']='https://arxiv.org/abs/2306.15666'
urls['A_wikipedia_signs_raw.wiki']='https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing'
urls['A_wikipedia_style_raw.wiki']='https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing/Style'

items=[]
for f in sorted(os.listdir(S)):
    if f.endswith('.pdf') and os.path.exists(os.path.join(S,f[:-4]+'.txt')): continue  # pdf+txt: ein Eintrag mit beiden Links
    u=urls.get(f)
    label=html.escape(u if u else f)
    extra=''
    if f.endswith('.txt') and os.path.exists(os.path.join(S,f[:-4]+'.pdf')):
        extra=f' · <a href="sources/{f[:-4]}.pdf">PDF</a>'
    if u:
        items.append(f'<li><a href="{html.escape(u)}">{label}</a> · <a href="sources/{f}">lokale Kopie</a>{extra}</li>')
    else:
        items.append(f'<li>{html.escape(f)} · <a href="sources/{f}">lokale Kopie</a></li>')
srcs='\n'.join(items)

head='''<!DOCTYPE html>
<html lang="de">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Wie unterscheide ich Slop von Qualität?</title>
<meta name="description" content="Slop ist Text ohne Absender, ohne Risiko und ohne Überraschung, egal wer ihn schrieb. Mit Text-Prüfer im Browser, Detektor-Befunden und Strategien.">
<script>try{var t=localStorage.getItem('slop-theme');if(t==='dark'||t==='light')document.documentElement.dataset.theme=t;}catch(e){}</script>
<style>
'''+rd('part_css.css')+'''
</style>
</head>
<body>
<div class="wrap">
'''
body=rd('part_body1.html')+rd('part_body2.html').replace('@@SOURCES@@',srcs)
tail='''
</div>
<script>
'''+rd('part_data.js')+'\n'+rd('part_tool.js')+'''
</script>
</body>
</html>
'''
out=head+body+tail
open(os.path.join(base,'bericht.html'),'w',encoding='utf-8').write(out)
print(len(out),len(items))
# fehlende lokale Links prüfen
missing=[m for m in re.findall(r'href="(sources/[^"]+)"',out) if not os.path.exists(os.path.join(base,m))]
print('fehlend:',sorted(set(missing)))
