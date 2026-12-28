"""python3 gerar.py [PASTA]: desenha todas as dicas (4 telas) em ../avisos ou, com PASTA, so para conferir."""
import sys,json
from datetime import date,timedelta
from trimestre1 import *
from trimestre2 import D2
from trimestre3 import D3
from trimestre4 import D4
import janeiro,dicas as k
DATAS=dict(cisnes='2026-12-28',tema='2026-12-30',ampulheta='2027-01-01',leitura='2027-01-04',artigo='2027-01-06',vagalumes='2027-01-08',pergunta='2027-01-11',hipotese='2027-01-13',objetivos='2027-01-15',pdf='2027-01-18')
def todas():
    for d in k.D:
        e,r=E0[d[0]];b=html(d,2)
        yield DATAS[d[0]],d[0],d[3],[html(d,1),tela(d,e[0],I[e[1]],cartas(e[2])),tela(d,'O erro<br>comum',I[r[0]],erro(*r[1:])),b]
    for x in janeiro.J:yield DATAS[x[0][0]],x[0][0],x[0][3],telas(x)
    for dt,n,bg,se,ti,ce,ci_,fr,fo,e,r,p in D1+D2+D3+D4:
        d=(n,bg,se,ti,ce,ci_,fr,F_[fo]);k.PR[n]=(I[p[0]],p[1])
        yield dt,n,ti,[html(d,1),tela(d,e[0],I[e[1]],cartas(e[2])),tela(d,'O erro<br>comum',I[r[0]],erro(*r[1:])),html(d,2).replace('<svg width=300 height=260','<svg style="margin-top:30px" width=280 height=243')]
_t=todas
NOVAS=json.load(open(Path(__file__).with_name('datas.json')))  # dia de cada dica por editoria (segunda, quarta, sexta)
def todas():
    for dt,*x in _t():yield (NOVAS.get(x[0],dt),*x)
if __name__=='__main__':
    raiz=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'avisos';tmp=Path('/tmp/g.html');lista=[]
    with sync_playwright() as p:
        b=p.chromium.launch(args=['--allow-file-access-from-files']);pg=b.new_page(viewport=dict(width=1080,height=1920))
        for dt,n,ti,hs in todas():
            dia=date.fromisoformat(dt);assert dia.weekday() in(0,2,4),dt
            o=raiz/f'{dt}-dica-{n}';o.mkdir(parents=True,exist_ok=True);(o/'ate.txt').write_text(f'{dia+timedelta(1)}\n');(o/'hora.txt').write_text('12\n');lista.append([dt,n,ti.replace('<br>',' ')])
            for i,h in enumerate(hs):
                tmp.write_text(h);pg.goto(f'file://{tmp}');pg.evaluate('document.fonts.ready')
                a,v,q,f=pg.evaluate("(()=>{const r=document.querySelector('.r').getBoundingClientRect(),c=document.querySelector('.c,.l').getBoundingClientRect(),q=Math.max(...[...document.querySelectorAll('h1')].map(e=>{const g=document.createRange();g.selectNodeContents(e);return g.getBoundingClientRect().right}));return[document.body.scrollHeight,Math.round(r.top-c.bottom),Math.round(q),Math.round(document.querySelector('.r p').getBoundingClientRect().bottom)]})()")
                if a>1920 or v<26 or q>(1012 if i==0 else 560) or f>1800:print('AJUSTAR',n,i+1,a,v,q,f)
                pg.screenshot(path=str(o/f'{i+1}.jpg'),type='jpeg',quality=90)
    json.dump(lista,open('/tmp/dicas.json','w'),ensure_ascii=False);print(len(lista),lista[0][0],lista[-1][0])
