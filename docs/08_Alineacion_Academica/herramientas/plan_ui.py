import sys, json, re
sys.path.insert(0,'/home/claude/scripts')
from gdoc import *
SNAP=sys.argv[1]; BATCH=sys.argv[2]
d,tab=load(SNAP); P=paragraphs(tab)
# global maps
idx2={}  # doc index -> (par_id, pos_in_par)
partexts=[]
for k,p in enumerate(P):
    s=''.join(c for c,i,f in p['chars'])
    partexts.append(s)
    for j,(c,i,f) in enumerate(p['chars']): idx2[i]=(k,j)
FNT='\n'.join(''.join(r.get('textRun',{}).get('content','') for e in f['content'] if 'paragraph' in e for r in e['paragraph']['elements']) for f in tab.get('footnotes',{}).values())
ALL=('\n'.join(partexts)+'\n'+FNT).lower()
VIS=('\n'.join(''.join(c for c,i,f in p['chars'] if f!='del') for p in P)+'\n'+FNT).lower()
BAD=set([FN,IMG,'\ue907','\x02','\n','\x0b'])
EXTRA=['']
def count(k): return max(ALL.count(k.lower()), VIS.count(k.lower()))+EXTRA[0].lower().count(k.lower())
def prefix_key(pi,pos):
    ch=P[pi]['chars']; best=None
    for L in range(8,120):
        st=pos-L
        if st<0: return None
        seg=ch[st:pos]
        if any(c in BAD or f=='ins' for c,i,f in seg): return None
        k=''.join(c for c,i,f in seg)
        if k.startswith(' ') : continue
        if count(k)==1: return k
    return None
def suffix_key(pi,pos,limit):
    ch=P[pi]['chars']
    for L in range(8,120):
        en=pos+L
        if en>min(len(ch),limit): return None
        seg=ch[pos:en]
        if any(c in BAD or f=='ins' for c,i,f in seg): return None
        k=''.join(c for c,i,f in seg)
        if k.endswith(' '): continue
        if count(k)==1: return k
    return None
B=json.load(open(BATCH))
ops=[]; i=0
while i<len(B):
    x=B[i]
    if 'deleteContentRange' in x:
        a=x['deleteContentRange']['range']['startIndex']; b=x['deleteContentRange']['range']['endIndex']
        new=''
        if i+1<len(B) and 'insertText' in B[i+1] and B[i+1]['insertText']['location']['index']==a:
            new=B[i+1]['insertText']['text']; i+=1
        ops.append((a,b,new))
    else:
        a=x['insertText']['location']['index']; ops.append((a,a,x['insertText']['text']))
    i+=1
plan=[]; prev_a=10**9
for n,(a,b,new) in enumerate(ops):
    pi,pos=idx2[a]
    old=''.join(P[idx2[j][0]]['chars'][idx2[j][1]][0] for j in range(a,b)) if b>a else ''
    k=prefix_key(pi,pos); mode='prefijo'
    if not k:
        lim=len(P[pi]['chars']) if b==a else len(P[pi]['chars'])
        k=suffix_key(pi,pos, lim); mode='sufijo'
        # suffix must stay inside region untouched by previously applied (higher) ops
        if k and a+len(k)>prev_a: k=None
    plan.append(dict(n=n+1,a=a,b=b,L=b-a,old=old,new=new,key=k,mode=mode if k else 'SIN-ANCLA'))
    prev_a=a
    EXTRA[0]+='\n'+new
json.dump(plan,open('/home/claude/work/plan_ui_v2b.json','w'),ensure_ascii=False,indent=1)
print(len(plan),'operaciones de interfaz;', sum(1 for p in plan if p['mode']=='SIN-ANCLA'),'sin ancla')
for p in plan:
    if p['mode']=='SIN-ANCLA' or p['L']>60: print(p['n'],p['mode'],p['a'],p['L'],repr(p['old'][:60]),'->',repr(p['new'][:50]))
