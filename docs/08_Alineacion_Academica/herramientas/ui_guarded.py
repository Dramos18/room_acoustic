import json,sys
P={p['n']:p for p in json.load(open('/home/claude/work/plan_ui_v2b.json'))}
TAB=129539268
def K(t,s="Key",rep=None):
    d={"action":"key","text":t,"tabId":TAB,"action_summary":s}
    if rep: d["repeat"]=rep
    return {"name":"computer","input":d}
def T(t,s="Suggest text"): return {"name":"computer","input":{"action":"type","text":t,"tabId":TAB,"action_summary":s}}
def W(s=1): return {"name":"computer","input":{"action":"wait","duration":s,"tabId":TAB}}
def JS(code): return {"name":"javascript_tool","input":{"action":"javascript_exec","tabId":TAB,"text":code}}
GMODE=JS("const m=document.querySelector('.docs-mode-switcher'); if(!m||!m.classList.contains('suggest-mode')) throw new Error('GUARD: modo'); 'modo ok'")
GFOCUS=JS("const i=document.querySelector('input[aria-label=\"Buscar en el documento\"]'); if(!i||document.activeElement!==i) throw new Error('GUARD: foco'); i.select(); if(i.selectionStart!==0||i.selectionEnd!==i.value.length) throw new Error('GUARD: seleccion'); 'foco ok'")
def GONE(anchor):
    a=json.dumps(anchor)
    return JS("const i=document.querySelector('input[aria-label=\"Buscar en el documento\"]'); let n=i; for(let k=0;k<6;k++) n=n.parentElement; const t=n.innerText.replace(/\\s+/g,' '); if(i.value!=="+a+") throw new Error('GUARD: consulta distinta: '+i.value); if(!/(^| )1 de 1( |$)/.test(t)) throw new Error('GUARD: coincidencias: '+t); 'una coincidencia'")
def find(anchor):
    return [GMODE,K("ctrl+f","Opens the find box"),W(1),GFOCUS,T(anchor,"Types the search anchor"),K("Return","Goes to the match"),W(1),GONE(anchor),K("Escape","Closes the find box")]
def sel(L):
    a=[]
    while L>0:
        r=min(L,100); a.append(K("shift+Right","Selects the text to replace",r)); L-=r
    return a
def write(new):
    a=[]
    for i,part in enumerate(new.split('\n')):
        if i>0: a.append(K("Return","Suggests a new paragraph"))
        while part:
            if len(part)<=150: a.append(T(part)); break
            k=part.rfind(' ',0,150)
            if k<=0: k=150
            a.append(T(part[:k])); part=part[k:]
    return a
def std(n):
    p=P[n]; a=find(p['key'])+[K("Right" if p['mode']=='prefijo' else "Left","Places the cursor at the change point")]+sel(p['L'])
    a+= [K("Delete","Suggests deleting the selection")] if p['new']=='' else write(p['new'])
    return a
M={}
M[16]=find("resultados de usabilidad")+[K("Right"),K("Tab","Moves to the OE cell"),K("Home")]+write(P[16]['new'])
M[31]=find("El trabajo se realizó en pareja")+[K("Left"),K("Left","Moves to the end of the previous paragraph")]+write(P[31]['new'])
M[34]=find("Pruebas y verificación; documentación y entrega")+[K("Right"),K("Tab","Moves to the last cell"),K("End"),K("Right","Leaves the table"),K("End","Moves to the end of the source line")]+write(P[34]['new'])
M[35]=find("Pruebas y verificación; documentación y entrega")+[K("Right"),K("Tab","Moves to the OE cell"),K("Home")]+write(P[35]['new'])
M[49]=find("El proyecto no siguió una sola metodología")+[K("Left"),K("Left","Moves to the end of the heading"),K("shift+Home","Selects the heading text")]+write(P[49]['new'])
M[50]=find("Escala de Carrión (6.1.5)")+[K("Right"),K("Right","Leaves the table"),K("End","Moves to the end of the source line")]+write(P[50]['new'])
M[53]=find("(6) a (9)")+[K("Left"),K("Right","Skips the parenthesis"),K("shift+Right","Selects 6) a",4)]+write(P[53]['new'])
M[78]=find("Una investigación puede clasificarse según")+[K("Left"),K("Left","Moves to the end of the 7.1 heading"),K("Home"),K("Left","Moves to the end of the chapter title")]+write(P[78]['new'])
order=[16,17,18,19,20]+list(range(23,31))+[31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,49,48,50]+list(range(51,79))
out={}
for n in order: out[n]=M[n] if n in M else std(n)
json.dump({'order':order,'ops':out},open('/home/claude/work/guarded.json','w'),ensure_ascii=False)
def group(ns): 
    s=[]
    for n in ns: s+=out[n]
    return s
if len(sys.argv)>1:
    ns=[int(x) for x in sys.argv[1].split(',')]
    g=group(ns)
    for x in g: x['input'].pop('action_summary',None)
    print(json.dumps(g,ensure_ascii=False))
