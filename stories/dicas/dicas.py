"""Dicas de metodologia para os stories (2 telas cada): python3 dicas.py
Grava em ../avisos/AAAA-MM-DD-dica-nome/ (1.jpg, 2.jpg e ate.txt). Citacao e pagina sempre conferidas no livro."""
import math,random
from pathlib import Path
from playwright.sync_api import sync_playwright
T,P,O,L,LL,RO,IN,R,AM,V='#1A1530','#FCFBFF','#FF7A45','#B8A6F5','#E3DBFD','#DDBDF2','#9A82E8','#5B3FC0','#FFD9A8','#C9E4D6'
def tx(x,y,s,z=30,c=T,a='middle',w=600,f='IS',e=''):return f'<text x="{x}" y="{y}" font-size="{z}" fill="{c}" text-anchor="{a}" font-weight="{400 if f=="YS" else w}" font-family="{f}" {e}>{s}</text>'
def rc(x,y,w,h,f,r=0,sw=5,st=T,e=''):return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}" stroke="{st}" stroke-width="{sw}" {e}/>'
def pa(d,f='none',sw=5,st=T,e=''):return f'<path d="{d}" fill="{f}" stroke="{st}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round" {e}/>'
def g(x,y,s,c,r=0):return f'<g transform="translate({x} {y}) rotate({r}) scale({s})">{c}</g>'
def folha(w,h,c='',d=34,f=P):return pa(f'M0 0H{w-d}L{w} {d}V{h}H0Z',f)+pa(f'M{w-d} 0V{d}H{w}Z',O)+c
def lin(x,y,w,c=T,s=7,o=1):return pa(f'M{x} {y}H{x+w}',sw=s,st=c,e=f'opacity="{o}"')
def pino(c=O,k=P):return pa('M50 127C40 105 5 84 5 49A45 45 0 0 1 95 49C95 84 60 105 50 127Z',c)+pa('M31 21H56L70 35V76H31Z',k,0)+pa('M56 21V35H70Z',T,0)+pa('M39 47H62M39 56H62M39 65H53',sw=4)
# --- cenas (area 960 x 640)
def cisne(cor,bico):
    n='M120 112C172 96 100 60 124 24C132 12 148 14 152 26'
    return (pa(n,sw=33)+pa('M150 20L182 38L150 44Z',bico,5)+pa(n,sw=23,st=cor)
     +pa('M134 96C128 72 70 70 44 88C28 98 12 90 -4 70C-6 118 24 150 76 150C126 150 150 126 142 100Z',cor)+pa('M128 103C140 100 142 92 139 86',sw=15,st=cor)
     +pa('M30 112C54 134 92 130 108 110',sw=4,st=P if cor==T else T)+f'<circle cx="146" cy="27" r="4.500" fill="{P if cor==T else T}"/>')
def c1():
    s=rc(0,30,960,610,L,28,5)
    for l in range(3):
        for i in range(4):
            x=60+i*222+(l%2)*18;y=70+l*188;k=(l==1 and i==2)
            s+=pa(f'M{x-22} {y+140}q22 -14 44 0t44 0t44 0t44 0t44 0',sw=5,st=P)
            s+=g(x,y,.98,cisne(T if k else P,O if k else AM))
            s+=pa(f'M{x-10} {y+154}q22 -12 44 0t44 0t44 0t44 0',sw=5,st=R)
    return s
def c2():
    s=''
    cols=[IN,P,RO,None,V,LL,AM];x=250
    for i,c in enumerate(cols):
        w=[52,62,46,92,56,48,60][i];h=[110,128,96,150,120,104,126][i]
        s+=rc(x,166-h,w,h,c or O,5)+rc(x,166-h+18,w,10,P if c!=P else T,0,3)
        if not c:s+=tx(0,0,'seu tema',22,T,f='YS',e=f'transform="translate({x+58} 156) rotate(-90)"').replace('text-anchor="middle"','text-anchor="start"')
        x+=w+7
    s+=rc(200,166,560,22,'#8C5A3C',5)
    s+=pa('M262 188L226 640M698 188L734 640',sw=30)+pa('M262 188L226 640M698 188L734 640',sw=19,st='#C98A66')
    tt=[('4','O método cabe na sua experiência'),('3','Você consegue ler essas fontes'),('2','As fontes estão ao seu alcance'),('1','O tema interessa a você')]
    for i,(n,t) in enumerate(tt):
        y=226+i*102;w=670+i*34;x=480-w/2
        s+=rc(x,y,w,74,[LL,V,RO,AM][i],10)+f'<circle cx="{x+46}" cy="{y+37}" r="25" fill="{T}"/>'+tx(x+46,y+48,n,30,P,f='YS')+tx(x+88,y+49,t,34,a='start')
    return s
def c3():
    m=480;f=lambda y:112+218*math.sin(min(1,abs(y-320)/200)*math.pi/2)**1.7
    bd=[(75,140,'Visão geral do tema',LL),(140,206,'O que já se sabe',L),(206,268,'Sua pergunta',IN),(268,372,None,O),(372,434,'Os achados',IN),(434,500,'Diálogo com a área',L),(500,565,'Limites e novos estudos',LL)]
    s=''
    for a,b,t,c in bd:
        ys=[a+(b-a)*q/12 for q in range(13)];s+=pa('M'+'L'.join(f'{m+f(y):.1f} {y:.1f}' for y in ys)+'L'+'L'.join(f'{m-f(y):.1f} {y:.1f}' for y in ys[::-1])+'Z',c)
        if t:s+=tx(m,(a+b)/2+11,t,32)
    s+=tx(m,315,'Método e',31)+tx(m,347,'resultados',30)
    s+=rc(80,30,800,44,'#8C5A3C',10)+rc(80,566,800,44,'#8C5A3C',10)
    for sx in(104,838):s+=rc(sx,74,18,492,'#C98A66',0,4)
    s+=tx(226,330,'específico',32,f='YS')+tx(734,330,'específico',32,f='YS')
    return s
def c4():
    def pg(c):return folha(150,176,c)
    ls=lambda c=T,o=1:''.join(lin(20,56+i*24,[104,110,88,110,62][i],c,7,o) for i in range(5))
    a=pg(ls()+pa('M20 66H62M78 90H128M20 138H70',sw=6,st=O))+g(112,120,1,f'<circle r="34" fill="{AM}" fill-opacity=".55" stroke="{T}" stroke-width="6"/>'+pa('M25 25L50 50',sw=12))
    b=pg(rc(14,92,122,28,O,4,0)+ls())+pa('M166 106H190M180 94L166 106L180 118',sw=6)
    c=pg(ls())+g(-34,96,1,rc(0,0,64,84,IN,4)+lin(12,22,38,P))+g(126,30,1,rc(0,0,64,84,RO,4)+lin(12,22,38))+pa('M34 128Q70 150 124 74',sw=5,st=O,e='stroke-dasharray="3 12"')
    d=pg(ls(o=.35))+g(90,48,1,pa('M0 0H110V76H46L22 102V76H0Z',AM)+tx(55,56,'?',58,f='YS'))
    e=pg(''.join(lin(20,56+i*24,[104,110,88,40][i],R) for i in range(4)))+g(86,130,1,pa('M0 0L70 -92L94 -74L24 18L-6 24Z',O)+pa('M56 -74L80 -56',sw=4),0)
    s='';dd=[(a,'Preparar','análise textual',P),(b,'Compreender','análise temática',LL),(c,'Interpretar','análise interpretativa',V),(d,'Discutir','problematização',RO),(e,'Escrever','síntese pessoal',AM)]
    for i,(q,t,u,k) in enumerate(dd):
        x=(i*326) if i<3 else 163+(i-3)*326;y=6 if i<3 else 326
        s+=rc(x+2,y,304,306,k,16)+g(x+86,y+26,.93,q)+f'<circle cx="{x+36}" cy="{y+38}" r="23" fill="{T}"/>'+tx(x+36,y+49,i+1,29,P,f='YS')+tx(x+154,y+246,t,34,f='YS')+tx(x+154,y+282,u,26,w=500)
    return s
def c5():
    x=250;s=g(x,4,1,folha(460,632,d=70))
    se=[('Título',24,56,O),('Resumo',94,86,O),('Introdução',194,96,LL),('Método',304,76,LL),('Resultados',394,96,LL),('Conclusão',504,92,O)]
    for t,y,h,c in se:
        w=350 if y<90 else 412
        s+=rc(x+24,y+4,w,h,c,8,4)+tx(x+44,y+42,t,32,a='start')
        if h>80:s+=lin(x+46,y+66,w-60,T,6,.35)
    s+=pa(f'M{x-8} 56H190Q130 56 130 96Q130 140 180 140H{x-4}',sw=9,st=O)+pa(f'M{x-22} 122L{x} 140L{x-22} 158',sw=9,st=O)
    s+=pa(f'M{x+470} 146C826 156 832 552 {x+476} 556',sw=9,st=O,e='stroke-dasharray="2 20"')+pa(f'M{x+498} 534L{x+474} 556L{x+500} 574',sw=9,st=O)
    for n,cx,cy in((1,90,56),(2,90,150),(3,896,226)):s+=f'<circle cx="{cx}" cy="{cy}" r="36" fill="{T}"/>'+tx(cx,cy+15,n,42,P,f='YS')
    s+=''.join(tx(896,300+i*36,t,28) for i,t in enumerate(['já sabe','o básico?','pule!']))
    s+=''.join(tx(110,330+i*36,t,29) for i,t in enumerate(['volte aqui','se precisar']))+pa('M110 390V430H228M210 414L230 430L210 446',sw=6)
    return s
def c6():
    random.seed(4);s=''
    s+=pa('M480 470C400 420 210 424 90 452V632C220 606 400 604 480 640C560 604 740 606 870 632V452C750 424 560 420 480 470Z',P)+pa('M480 470V640')
    for i in range(4):
        y=490+i*30;s+=pa(f'M136 {y}C240 {y-20} 360 {y-16} 440 {y+16}',sw=4,st=L)+pa(f'M824 {y}C720 {y-20} 600 {y-16} 520 {y+16}',sw=4,st=L)
    for i,(x,y,t) in enumerate([(170,90,'e se...?'),(478,50,'reler!'),(770,96,'título?'),(120,262,'fonte'),(392,212,'ouvir o grupo'),(716,250,'isto é tema'),(300,340,'por quê?'),(590,346,'anotar já')]):
        s+=f'<circle cx="{x}" cy="{y}" r="92" fill="url(#lz)"/>'+pa(f'M{x-6} {y-8}q-30 -30 -36 2q8 14 36 -2M{x+6} {y-8}q30 -30 36 2q-8 14 -36 -2',LL,3)+f'<ellipse cx="{x}" cy="{y-10}" rx="9" ry="13" fill="{R}" stroke="{P}" stroke-width="3"/><ellipse cx="{x}" cy="{y+9}" rx="10" ry="14" fill="{AM}"/>'+tx(x,y+62,t,34,AM,f='YS')
    for i in range(26):s+=f'<circle cx="{random.randint(0,960)}" cy="{random.randint(0,430)}" r="{random.choice([2,3,4])}" fill="{AM}" opacity="{random.choice([.4,.7])}"/>'
    return s
D=[
 ('cisnes',LL,'Metodologia','Mil cisnes brancos<br>não provam a regra',c1,'“[...] isso não justifica a conclusão de que todos os cisnes são brancos” (Popper, 2001, p. 28).','Basta um caso contrário para a regra cair.','POPPER, Karl R. <b>A lógica da pesquisa científica</b>. Tradução: Leonidas Hegenberg e Octanny Silveira da Mota. 9. ed. São Paulo: Cultrix, 2001.'),
 ('tema',L,'Metodologia','Quatro degraus até<br>um tema possível',c2,'Escolha “uma tese que esteja à altura de fazer” (Eco, 2008, p. 6).','Se faltar um degrau, ajuste o tema antes de começar.','ECO, Umberto. <b>Como se faz uma tese</b>. Tradução: Gilson Cesar Cardoso de Souza. 21. ed. São Paulo: Perspectiva, 2008.'),
 ('ampulheta',AM,'Escrita','Seu artigo tem forma<br>de ampulheta',c3,'A ideia é dar ao texto “o formato de ampulheta” (Oliveira, 2014, p. 74).','Começa amplo, afunila na pesquisa e volta a abrir.','OLIVEIRA, Manoela Ziebell de. Como escrever um artigo empírico. <i>In</i>: KOLLER, Sílvia H.; COUTO, Maria Clara P. de Paula; HOHENDORFF, Jean Von (org.). <b>Manual de produção científica</b>. Porto Alegre: Penso, 2014. p. 71-89.'),
 ('leitura',IN,'Leitura','Um texto, cinco<br>leituras',c4,'O método serve para “fornecer instrumentos para o trabalho intelectual” (Severino, 2017, n.p., e-book).','A cada volta ao texto, uma tarefa diferente.','SEVERINO, Antônio Joaquim. <b>Metodologia do trabalho científico</b>. 24. ed. rev. e atual. São Paulo: Cortez, 2017. E-book.'),
 ('artigo',V,'Leitura','Artigo não se lê<br>de capa a capa',c5,'“A leitura de artigos científicos não deve ser de capa a capa” (Aquino, 2010, p. 92).','Título, resumo e, só então, decida o próximo passo.','AQUINO, Italo de Souza. <b>Como ler artigos científicos</b>: da graduação ao doutorado. 2. ed. São Paulo: Saraiva, 2010.'),
 ('vagalumes',T,'Metodologia','Um caderno para as<br>ideias que piscam',c6,'“Esse caderno registrará suas intermitências de luz” (Diniz, 2024, n.p., e-book).','Anote na hora. Depois você decide o que fica.','DINIZ, Debora. <b>Carta de uma orientadora</b>: sobre pesquisa e escrita acadêmica. Rio de Janeiro: Civilização Brasileira, 2024. E-book.'),
]
F=str(Path(__file__).resolve().parents[2]/'fontes')+'/'
DATA=dict(cisnes='2026-12-29',tema='2026-12-30',ampulheta='2027-01-05',leitura='2027-01-07',artigo='2027-01-12',vagalumes='2027-01-14')
def livrao():return rc(0,0,150,230,O,8)+rc(0,28,150,16,P,0,4)+tx(75,120,'seu',34,f='YS')+tx(75,158,'tema',34,f='YS')
def marca():return folha(190,230,''.join(lin(24,62+i*32,[136,142,120,142,80][i]) for i in range(5)))+rc(20,112,150,28,O,4,0,e='opacity=".75"')+g(150,196,1.15,pa('M0 0L70 -92L94 -74L24 18L-6 24Z',O)+pa('M56 -74L80 -56',sw=4))
def lapis():return folha(190,230,''.join(lin(24,62+i*32,[136,142,120,60][i],R) for i in range(4)))+g(104,186,1.3,pa('M0 0L70 -92L94 -74L24 18L-6 24Z',O)+pa('M56 -74L80 -56',sw=4))
def vaga():return f'<circle cx="120" cy="120" r="170" fill="url(#lz)"/>'+g(120,120,3,pa('M-6 -8q-30 -30 -36 2q8 14 36 -2M6 -8q30 -30 36 2q-8 14 -36 -2',LL,2)+f'<ellipse cy="-10" rx="9" ry="13" fill="{R}" stroke="{P}" stroke-width="2"/><ellipse cy="9" rx="10" ry="14" fill="{AM}"/>')
PR=dict(
 cisnes=(lambda:g(0,20,1.5,cisne(T,O)),['Troque “todos” por “os casos que estudei”','Procure o exemplo que contraria sua hipótese','Diga em que condições a conclusão vale','Não esconda o caso que não encaixa']),
 tema=(lambda:g(60,0,1,livrao()),['Eu leria sobre isso sem ninguém pedir?','Consigo chegar aos livros e documentos?','Dou conta do idioma e do nível das fontes?','Já usei esse método ou tenho quem me ensine?']),
 ampulheta=(lambda:g(-70,-10,.42,c3()),['Abra com o tema, antes da sua pesquisa','Termine a introdução com a pergunta','Conte método e resultados na ordem em que aconteceram','Na discussão, volte à pergunta do começo']),
 leitura=(lambda:g(20,0,1,lapis()),['Leia tudo uma vez e pesquise autor e termos','Escreva a ideia central com suas palavras','Compare com outro autor do mesmo tema','Anote uma dúvida e redija a sua síntese']),
 artigo=(lambda:g(20,0,1,marca()),['Veja a data: há algo mais novo?','Marque toda palavra que não entender','Escreva suas ideias no próprio artigo','No fim, releia o resumo']),
 vagalumes=(vaga,['Separe um caderno só para isso','Anote a ideia do jeito que ela vier','Leve o caderno para a orientação','Releia quando for fechar o tema']))
# --- selo do tema da dica: Metodologia, Escrita, Leitura ou Publicação
def flor(r,n=14,a=7):return 'M'+'L'.join(f'{(r+a*math.cos(n*t))*math.cos(t):.1f} {(r+a*math.cos(n*t))*math.sin(t):.1f}' for t in(i/(n*12)*math.tau for i in range(n*12)))+'Z'
def s_lupa():return pa('M18 14L42 36',sw=17)+pa('M20 16L41 35',sw=7,st=AM)+f'<circle cx="-4" cy="-10" r="31" fill="{P}" stroke="{T}" stroke-width="6"/>'+pa('M-20 -18H12M-20 -7H12M-20 4H0',sw=5)
def s_lapis():return g(-4,4,1,pa('M-34 32L-28 6L22 -44L46 -20L-4 30Z',AM,5)+pa('M12 -34L36 -10L46 -20L22 -44Z',P,5)+pa('M-34 32L-31 19L-21 29Z',T,3))+pa('M8 32H42',sw=5)
def s_livro():return pa('M0 -20C-14 -32 -34 -32 -48 -26V22C-34 16 -14 16 0 28C14 16 34 16 48 22V-26C34 -32 14 -32 0 -20Z',P,5)+pa('M0 -20V28',sw=5)+pa('M-37 -14Q-24 -18 -11 -10M-37 0Q-24 -4 -11 4M37 -14Q24 -18 11 -10M37 0Q24 -4 11 4',sw=4)
def s_aviao():return pa('M-46 -8L46 -40L18 30L-2 8Z',P,5)+pa('M46 -40L-2 8L-6 32L10 20',AM,5)+pa('M46 -40L-2 8',sw=5)
SELOS={'Metodologia':(O,s_lupa),'Escrita':(IN,s_lapis),'Leitura':(V,s_livro),'Publicação':(RO,s_aviao)}
def selo(k):
    c,ic=SELOS[k];w=max(130,len(k)*17+44)
    return (pa(flor(84),c,6)+f'<circle r="70" fill="none" stroke="{T}" stroke-width="3" stroke-dasharray="2 9" stroke-linecap="round"/>'+g(0,-20,1.12,ic())
     +pa(f'M{-w/2-16} 38H{w/2+16}L{w/2+3} 64L{w/2+16} 90H{-w/2-16}L{-w/2-3} 64Z',T,5)+rc(-w/2,30,w,64,P,5,5)+tx(0,51,'dica de',19,T,w=600)+tx(0,82,k,32,T,f='YS'))
def html(d,tela=1):
    n,bg,tag,ti,cena,cit,ex,ref=d;k=P if bg==T else T
    ff=''.join(f"@font-face{{font-family:IS;font-weight:{w};src:url(file://{F}instrument-sans-latin-{w}-normal.woff2)}}" for w in(400,500,600,700))
    defs=f'<defs><radialGradient id=lz><stop offset=0 stop-color="{AM}" stop-opacity=".55"/><stop offset=1 stop-color="{AM}" stop-opacity=0 /></radialGradient></defs>'
    if tela==1: meio=f'<h1>{ti}</h1><svg class=i width=940 height=627 viewBox="0 0 960 640">{defs}{cena()}</svg><div class=c>{cit}<span>{ex}</span></div>'
    else:
        ic,pr=PR[n]
        meio=f'<div class=h><h1>Na<br>prática</h1><svg width=300 height=260 viewBox="0 0 270 234" style="overflow:visible">{defs}{ic()}</svg></div><div class=l>'+''.join(f'<div class=p><svg width=62 height=62 viewBox="0 0 62 62">{rc(4,4,54,54,O,10)}{pa("M17 32L27 43L47 19",sw=8)}</svg><div>{x}</div></div>' for x in pr)+'</div>'
    return f'''<!doctype html><meta charset=utf-8><style>@font-face{{font-family:YS;src:url(file://{F}young-serif-latin-400-normal.woff2)}}{ff}
*{{box-sizing:border-box}}body{{margin:0;width:1080px;height:1920px;background:{bg};color:{k};font-family:IS;display:flex;flex-direction:column}}
.t{{display:flex;justify-content:space-between;align-items:center;padding:190px 70px 0}}.m{{display:flex;gap:12px;align-items:center;font:36px/.96 YS}}
.g{{font-weight:600;font-size:30px;border:4px solid {k};border-radius:40px;padding:8px 24px}}h1{{font:400 86px/1.03 YS;margin:36px 70px 0}}
.c{{padding:0 70px;font-weight:600;font-size:40px;line-height:1.26;text-wrap:balance}}.c span{{display:block;font-weight:500;margin-top:12px}}svg.i{{display:block;margin:40px 70px 40px;flex-shrink:0;overflow:visible}}
.h{{display:flex;justify-content:space-between;align-items:center;padding:36px 190px 0 0}}.h h1{{font-size:116px}}.l{{margin:44px 70px 0;display:grid;gap:22px}}
.p{{background:{P};color:{T};border:5px solid {T};border-radius:18px;padding:0 34px;height:168px;display:flex;gap:28px;align-items:center;font-size:43px;line-height:1.16;font-weight:600}}.p svg{{flex-shrink:0}}.p div{{text-wrap:balance}}
.r{{margin-top:auto;height:410px;background:{P};color:{T};border-top:5px solid {T};padding:34px 70px 0;font-size:29px;line-height:1.34;font-weight:500}}.r b{{font-weight:700}}.r p{{margin:16px 0 0;font:30px YS}}</style>
<div class=t><div class=m><svg width=44 height=58 viewBox="0 0 100 130">{pino(O if bg==T else T).replace(f'd="M56 21V35H70Z" fill="{T}"',f'd="M56 21V35H70Z" fill="{T if bg==T else O}"')}</svg><div>Onde<br>Submeter</div></div><svg width=250 height=212 viewBox="-128 -98 250 212" style="overflow:visible;margin:-60px -4px -36px;transform:rotate(5deg)">{selo(tag)}</svg></div>
{meio}<div class=r>{'' if tela==1 else 'Dicas do Onde Submeter a partir de: '}{ref}<p>@ondesubmeter</p></div>'''
if __name__=='__main__':
    from datetime import date,timedelta
    with sync_playwright() as p:
        b=p.chromium.launch(args=['--allow-file-access-from-files']);pg=b.new_page(viewport=dict(width=1080,height=1920));tmp=Path('/tmp/dica.html')
        for d in D:
            dia=date.fromisoformat(DATA[d[0]]);o=Path(__file__).resolve().parents[1]/'avisos'/f'{dia}-dica-{d[0]}';o.mkdir(parents=True,exist_ok=True);(o/'ate.txt').write_text(f'{dia+timedelta(3)}\n')
            for t in(1,2):
                tmp.write_text(html(d,t));pg.goto(f'file://{tmp}');pg.evaluate('document.fonts.ready')
                print(d[0],t,pg.evaluate("(()=>{const r=document.querySelector('.r').getBoundingClientRect(),c=document.querySelector('.c,.l').getBoundingClientRect(),q=document.querySelector('.r p').getBoundingClientRect();return[document.body.scrollHeight,Math.round(r.top-c.bottom),Math.round(q.bottom)]})()"))
                pg.screenshot(path=str(o/f'{t}.jpg'),type='jpeg',quality=93)
