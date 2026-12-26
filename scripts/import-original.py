"""Import the original public site from a local git clone, without a Windows checkout."""
from pathlib import Path
import subprocess, json, re
from html.parser import HTMLParser
from html import escape

ROOT = Path(__file__).resolve().parents[1]
class Node:
    def __init__(self, tag='', attrs=()): self.tag, self.attrs, self.children = tag, dict(attrs), []
    def find(self, tag=None, cls=None, id=None):
        return [n for n in self.walk() if (tag is None or n.tag == tag) and (cls is None or cls in n.attrs.get('class','').split()) and (id is None or n.attrs.get('id') == id)]
    def walk(self):
        for c in self.children:
            if isinstance(c, Node): yield c; yield from c.walk()
    def text(self): return re.sub(r'\s+', ' ', ''.join(c.text() if isinstance(c, Node) else c for c in self.children)).strip()
    def html(self):
        content = ''.join(c.html() if isinstance(c, Node) else escape(c) for c in self.children)
        attrs = ''.join(f' {k}="{escape(v or "", quote=True)}"' for k,v in self.attrs.items())
        return f'<{self.tag}{attrs}>{content}</{self.tag}>'
class Parser(HTMLParser):
    def __init__(self, text):
        super().__init__(convert_charrefs=True); self.root=Node(); self.stack=[self.root]; self.feed(text)
    def handle_starttag(self, tag, attrs):
        n=Node(tag,attrs); self.stack[-1].children.append(n)
        if tag not in ('img','meta','link','input','br','hr','source','wbr','area','base','embed','param'): self.stack.append(n)
    def handle_endtag(self, tag):
        for i in range(len(self.stack)-1,0,-1):
            if self.stack[i].tag == tag: self.stack=self.stack[:i]; break
    def handle_data(self, data): self.stack[-1].children.append(data)

repo = ROOT/'website'
listing=subprocess.check_output(['git','-C',str(repo),'ls-tree','-r','-z','HEAD'],text=True)
records=[line.split('\t',1) for line in listing.rstrip('\0').split('\0')]
proc=subprocess.Popen(['git','-C',str(repo),'cat-file','--batch'],stdin=subprocess.PIPE,stdout=subprocess.PIPE)
original=''
for meta,name in records:
    sha=meta.split()[2]; proc.stdin.write((sha+'\n').encode()); proc.stdin.flush()
    header=proc.stdout.readline(); size=int(header.split()[2]); data=proc.stdout.read(size); proc.stdout.read(1)
    if name=='index.html': original=data.decode(); continue
    if name in ('README.md','sitemap.xml'): continue
    # Windows cannot represent a directory ending in a period.
    name=name.replace('et-al./','et-al/')
    dest=ROOT/'public'/name; dest.parent.mkdir(parents=True,exist_ok=True)
    if name.endswith(('.html','.xml','.json','.css','.js')): data=data.replace(b'/authors/et-al./',b'/authors/et-al/')
    dest.write_bytes(data)
proc.stdin.close(); proc.wait()
doc=Parser(original).root
section=lambda id: doc.find(id=id)[0]
about=section('about')
bio=about.find(tag='h1')[0]
# Biography paragraphs have no class; education paragraphs have explicit classes.
biography=[p.html() for p in about.find(tag='p') if not p.attrs.get('class') and not p.text().startswith('Email:')]
education=[{'course':n.find(cls='course')[0].text(),'institution':n.find(cls='institution')[0].text()} for n in about.find(cls='description')]
def articles(id):
    items=[]
    for n in section(id).find(cls='stream-item'):
        a=n.find(cls='article-title')[0].find(tag='a')[0]
        links=[{'label':x.text(),'href':x.attrs['href']} for group in n.find(cls='btn-links') for x in group.find(tag='a')]
        for button in n.find(tag='button'):
            if button.attrs.get('data-filename'): links.append({'label':'BibTeX','href':button.attrs['data-filename']})
        item={'title':a.text(),'href':a.attrs['href'],'summary':next((x.text() for x in n.find(cls='article-style')),''),'links':links}
        if id=='featured':
            detail=Parser((ROOT/'public'/item['href'].strip('/')/'index.html').read_text(encoding='utf-8')).root
            date=next((x.attrs.get('content','') for x in detail.find(tag='meta') if x.attrs.get('property')=='article:published_time'),'')
            item['year']=re.search(r'-(\d{4})/$', item['href']).group(1)
            item['authors']=next((x.text() for x in n.find(cls='article-metadata')),'')
            venue=next((x.find(cls='col-md-9')[0].text() for x in detail.find(cls='row') if any(h.text()=='Publication' for h in x.find(cls='pub-row-heading')) and x.find(cls='col-md-9')),'')
            item['venue']=venue
        else: item['date']=next((x.text() for x in n.find(cls='article-date')),'')
        items.append(item)
    return items
projects=[]
for n in section('projects').find(cls='card'):
    a=n.find(tag='h4')[0].find(tag='a')[0]
    projects.append({'title':a.text(),'href':a.attrs['href'],'summary':next((p.text() for p in n.find(tag='p')),''),'image':n.find(tag='img')[0].attrs['src']})
recent=[]
for n in section('publications').find(cls='pub-list-item'):
    for a in n.find(tag='a'):
        if 's41591-023-02630-y' in a.attrs.get('href',''): a.children=['Commentary']
    for button in n.find(tag='button'):
        if button.attrs.get('data-filename'):
            button.tag='a'; button.attrs={'href':button.attrs['data-filename']}; button.children=['BibTeX']
    for icon in n.find(tag='i'): icon.children=[]
    recent.append(n.html())
data={'biography':biography,'education':education,'interests':[n.text() for n in about.find(cls='ul-interests')[0].find(tag='li')],'avatar':about.find(cls='avatar')[0].attrs['src'],'publications':articles('featured'),'recent':recent,'news':articles('posts'),'projects':projects,'services':[[n.text() for n in ul.find(tag='li')] for ul in section('skills').find(tag='ul')],'social':[a.attrs['href'] for a in about.find(cls='network-icon')[0].find(tag='a')]}
(ROOT/'src/data').mkdir(parents=True,exist_ok=True)
(ROOT/'src/data/profile.json').write_text(json.dumps(data,ensure_ascii=False,indent=2),encoding='utf-8')
print(f'Imported {len(records)} files, {len(data["publications"])} featured publications, {len(data["news"])} posts, {len(projects)} projects.')

