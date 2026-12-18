import json, re, difflib
FN='\x00'; IMG='\x01'
def load(path):
    d=json.load(open(path))['content']
    return d, d['tabs'][0]['documentTab']
def paragraphs(tab):
    """Yield dicts: start,end,style,bullet,chars:[(ch,idx,flag)] flag: ''|'ins'|'del'"""
    out=[]
    def walk(content, cell=None):
        for el in content:
            if 'paragraph' in el:
                p=el['paragraph']; chars=[]
                for r in p.get('elements',[]):
                    s=r.get('startIndex')
                    if 'textRun' in r:
                        tr=r['textRun']; fl='ins' if tr.get('suggestedInsertionIds') else ('del' if tr.get('suggestedDeletionIds') else '')
                        for k,c in enumerate(tr['content']): chars.append((c,s+k,fl))
                    elif 'footnoteReference' in r:
                        fr=r['footnoteReference']; fl='ins' if fr.get('suggestedInsertionIds') else ('del' if fr.get('suggestedDeletionIds') else '')
                        chars.append((FN,s,fl))
                    elif 'inlineObjectElement' in r: chars.append((IMG,s,''))
                    else:
                        e=r.get('endIndex',s+1)
                        for k in range(e-s): chars.append(('\x02',s+k,''))
                out.append(dict(start=el['startIndex'],end=el['endIndex'],style=p.get('paragraphStyle',{}).get('namedStyleType'),
                                bullet=p.get('bullet'),chars=chars,cell=cell,
                                text=''.join(c for c,i,f in chars if f=='').rstrip('\n')))
            elif 'table' in el:
                for ri,row in enumerate(el['table']['tableRows']):
                    for ci,cellx in enumerate(row['tableCells']):
                        walk(cellx['content'], (el['startIndex'],ri,ci))
    walk(tab['body']['content'])
    return out
TOK=re.compile(r'\w+|\s+|[^\w\s]',re.U)
def diff_ops(par,new):
    """Requests (descending) turning par visible text (no 'ins') into new. Existing 'del' chars are kept out."""
    vis=[(c,i) for c,i,f in par['chars'] if f=='' ]
    if vis and vis[-1][0]=='\n': vis=vis[:-1]
    old=''.join(c for c,i in vis)
    ot=TOK.findall(old); nt=TOK.findall(new)
    assert ''.join(ot)==old, 'tokenize'
    # token -> char offsets
    pos=[];k=0
    for t in ot: pos.append(k); k+=len(t)
    pos.append(len(old))
    ops=merge_ops(anchored_opcodes(ot,nt),ot)
    # self-check: rebuild new text from ops
    rb=''.join(''.join(ot[i1:i2]) if t=='equal' else ''.join(nt[j1:j2]) for t,i1,i2,j1,j2 in ops)
    assert rb==new, 'rebuild mismatch'
    reqs=[]
    for tag,i1,i2,j1,j2 in reversed(ops):
        if tag=='equal': continue
        ins=''.join(nt[j1:j2]); assert FN not in ins and IMG not in ins, (tag,ins)
        if i2>i1:
            a=vis[pos[i1]][1]; b=vis[pos[i2]-1][1]+1
            assert b-a==pos[i2]-pos[i1], 'non-contiguous range' 
            seg=old[pos[i1]:pos[i2]]; assert FN not in seg and IMG not in seg, ('would delete ref',seg)
            # range must be contiguous in doc (no hidden ins inside)
            reqs.append({'deleteContentRange':{'range':{'startIndex':a,'endIndex':b}}})
            if ins: reqs.append({'insertText':{'location':{'index':a},'text':ins}})
        else:
            a = vis[pos[i1]][1] if i1<len(ot) else ((vis[-1][1]+1) if vis else par['start'])
            reqs.append({'insertText':{'location':{'index':a},'text':ins}})
    return reqs, old
def anchored_opcodes(ot,nt):
    """Diff that keeps footnote/image refs (FN, IMG, \ue907) aligned when both sides have them in the same order."""
    anch=lambda t: t in (FN,IMG)
    ao=[i for i,t in enumerate(ot) if anch(t)]; an=[j for j,t in enumerate(nt) if anch(t)]
    if [ot[i] for i in ao]!=[nt[j] for j in an]:
        return difflib.SequenceMatcher(None,ot,nt,autojunk=False).get_opcodes()
    ops=[]; pi=pj=0
    for i,j in list(zip(ao,an))+[(len(ot),len(nt))]:
        for tag,a1,a2,b1,b2 in difflib.SequenceMatcher(None,ot[pi:i],nt[pj:j],autojunk=False).get_opcodes():
            ops.append((tag,a1+pi,a2+pi,b1+pj,b2+pj))
        if i<len(ot): ops.append(('equal',i,i+1,j,j+1))
        pi,pj=i+1,j+1
    return ops
def merge_ops(ops,ot,gap=3):
    out=[]
    for op in ops:
        if out and out[-1][0]!='equal' and op[0]!='equal':
            t,a1,a2,b1,b2=out.pop(); out.append(('replace',a1,op[2],b1,op[4])); continue
        out.append(op)
    # absorb short equal runs between changes
    res=[]
    i=0
    while i<len(out):
        op=out[i]
        if (op[0]=='equal' and res and res[-1][0]!='equal' and i+1<len(out) and out[i+1][0]!='equal'
            and (op[2]-op[1])<=gap and not any(t in (FN,IMG) for t in ot[op[1]:op[2]])):
            p=res.pop(); n=out[i+1]
            res.append(('replace',p[1],n[2],p[3],n[4])); i+=2; continue
        if res and res[-1][0]!='equal' and op[0]!='equal':
            p=res.pop(); res.append(('replace',p[1],op[2],p[3],op[4])); i+=1; continue
        res.append(op); i+=1
    return res
def find(pars,old,cell=False):
    hits=[p for p in pars if p['text']==old]
    if len(hits)!=1: raise SystemExit(f'{len(hits)} hits for: {old[:70]!r}')
    return hits[0]
