import sys,json,difflib
sys.path.insert(0,'/home/claude/scripts')
from gdoc import *
BASE,CUR,KS=sys.argv[1],sys.argv[2],sys.argv[3]
SEL=set()
for part in KS.split(','):
    if '-' in part: a,b=map(int,part.split('-')); SEL|=set(range(a,b+1))
    else: SEL.add(int(part))
B=json.load(open('/home/claude/work/batch_a2.json'))
# map plan op -> requests count
groups=[];i=0
while i<len(B):
    x=B[i]
    if 'deleteContentRange' in x and i+1<len(B) and 'insertText' in B[i+1] and B[i+1]['insertText']['location']['index']==x['deleteContentRange']['range']['startIndex']:
        groups.append(B[i:i+2]); i+=2
    else: groups.append([x]); i+=1
reqs=[r for n,g in enumerate(groups,1) if n in SEL for r in g]
def flat(path):
    d,t=load(path); seq=[]
    def walk(content):
        for el in content:
            if 'paragraph' in el:
                for r in el['paragraph'].get('elements',[]):
                    s=r['startIndex']
                    if 'textRun' in r:
                        tr=r['textRun']; f='ins' if tr.get('suggestedInsertionIds') else ('del' if tr.get('suggestedDeletionIds') else '')
                        for k,c in enumerate(tr['content']): seq.append([c,f,s+k])
                    elif 'footnoteReference' in r: seq.append([FN,'',s])
                    elif 'inlineObjectElement' in r:
                        f='del' if r['inlineObjectElement'].get('suggestedDeletionIds') else ('ins' if r['inlineObjectElement'].get('suggestedInsertionIds') else '')
                        seq.append([IMG,f,s])
                    else:
                        for k in range(r['endIndex']-s): seq.append(['\x02','',s+k])
            elif 'table' in el:
                seq.append(['\x03','',el['startIndex']])
                for row in el['table']['tableRows']:
                    for cell in row['tableCells']: walk(cell['content'])
            elif 'sectionBreak' in el: seq.append(['\x04','',el.get('startIndex',-5)])
            elif 'tableOfContents' in el: seq.append(['\x05','',el['startIndex']])
    walk(t['body']['content']); return seq,d
base,_=flat(BASE); cur,dc=flat(CUR)
# simulate on base: positions by doc index
pos={c[2]:n for n,c in enumerate(base)}
sim=[list(c) for c in base]
for r in reqs:  # descending order already
    if 'deleteContentRange' in r:
        a=r['deleteContentRange']['range']['startIndex']; b=r['deleteContentRange']['range']['endIndex']
        for n in range(pos[a],pos[b-1]+1):
            if sim[n][1]=='': sim[n][1]='del'
    else:
        a=r['insertText']['location']['index']; n=pos[a]
        sim[n:n]=[[c,'ins',-1] for c in r['insertText']['text']]
        pos={c[2]:k for k,c in enumerate(sim) if c[2]>=0}
acc=lambda s: ''.join(c[0] for c in s if c[1]!='del')
def region(s):
    t=acc(s); a=t.index('METODOLOGÍA\nTIPO') if 'METODOLOGÍA\nTIPO' in t else t.index('METODOLOGÍA\n'); b=t.index('RESULTADOS Y DESARROLLO')
    return t[:a],t[a:b],t[b:]
sb,sm,sa=region(sim); cb,cm,ca=region(cur)
print('antes del cap. 7 idéntico:',sb==cb,' | después (cap. 8 en adelante) idéntico:',sa==ca)
print('capítulo 7 idéntico a lo esperado:',sm==cm)
if sm!=cm:
    for l in difflib.unified_diff(sm.split('\n'),cm.split('\n'),'esperado','actual',lineterm='',n=0): print(l[:300])
# suggestion stats
def ids(path):
    d=json.load(open(path))['content']; s=json.dumps(d['tabs'][0]['documentTab']['body'])
    import re; return set(re.findall(r'"suggest\.[a-z0-9]+"',s))
nb=ids(BASE); nc=ids(CUR); print('ids de sugerencia nuevos:',len(nc-nb),' eliminados:',len(nb-nc))
if sb!=cb:
    sm_=difflib.SequenceMatcher(None,sb,cb,autojunk=False)
    for tag,i1,i2,j1,j2 in sm_.get_opcodes():
        if tag!='equal': print('ANTES-CAP7',tag,repr(sb[max(0,i1-80):i2+40]),'=>',repr(cb[max(0,j1-80):j2+40]))
