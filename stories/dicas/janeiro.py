"""Dicas de janeiro de 2027, quatro telas cada: python3 janeiro.py PASTA"""
import sys
from dicas import *
import dicas as k
def boneca(cor,r):
    return (pa('M0 -300C-62 -300 -84 -254 -80 -214C-76 -184 -112 -160 -116 -94C-118 -40 -96 0 -70 0H70C96 0 118 -40 116 -94C112 -160 76 -184 80 -214C84 -254 62 -300 0 -300Z',cor,6)
     +f'<circle cy="-226" r="50" fill="{AM}" stroke="{T}" stroke-width="5"/>'+pa('M-49 -236C-30 -246 -8 -258 0 -276C8 -258 30 -246 49 -236C44 -290 -44 -290 -49 -236Z',T,3)
     +pa('M-24 -222q7 7 14 0M10 -222q7 7 14 0M-9 -202q9 9 18 0',sw=4)+pa('M-114 -112C-60 -84 60 -84 114 -112',sw=5)
     +g(-34,-84,1,pa('M0 0H50L68 18V70H0Z',P,5)+pa('M50 0V18H68Z',r,5)+lin(12,34,42,s=5)+lin(12,50,30,s=5)))
# 1 pergunta
def cp():
    s='';x=[136,392,622,846]
    for i,(c,r,e) in enumerate([(IN,O,1.12),(RO,O,.95),(V,O,.74),(O,AM,.54)]):s+=g(x[i],392,e,boneca(c,r))
    s+=rc(0,392,960,20,'#8C5A3C',8)
    for i,(a,b) in enumerate([('Tema','educação'),('Recorte','evasão escolar'),('Contexto','ensino noturno'),('Pergunta','')]):s+=tx(x[i],462,a,36,f='YS')+tx(x[i],500,b,28,w=500)
    return s+pa('M846 482V524',sw=6,st=O)+rc(440,546,520,92,P,16)+pa('M828 548L846 520L864 548Z',P,5)+rc(831,545,30,10,P,0,0)+tx(700,584,'Por que estudantes que trabalham',28)+tx(700,619,'deixam a escola?',28)
def ilupa():return pa('M150 150L236 232',sw=44)+pa('M156 156L232 228',sw=24,st='#C98A66')+f'<circle cx="92" cy="92" r="84" fill="{P}" stroke="{T}" stroke-width="9"/>'+tx(92,130,'?',118,O,f='YS')
def igig():return g(130,236,.86,boneca(IN,O))
def ipeq():return g(130,234,.78,boneca(O,AM))
# 2 hipotese
def ch():
    s=rc(20,430,920,44,T,22)+''.join(f'<circle cx="{54+i*85}" cy="452" r="15" fill="{L}"/>' for i in range(11))+rc(90,474,26,150,'#8C5A3C',4)+rc(844,474,26,150,'#8C5A3C',4)
    s+=g(36,240,1,folha(160,186,tx(74,134,'?',120,O,f='YS')))+tx(118,214,'pergunta',34,f='YS')
    s+=pa('M330 330C330 300 280 282 280 226A66 66 0 0 1 412 226C412 282 362 300 362 330Z',AM,6)+pa('M334 326V268L316 240M358 326V268L376 240M334 268H358',sw=5)+rc(326,330,40,30,P,5)+rc(286,366,120,62,O,10)+tx(346,409,'talvez',34,f='YS')+tx(346,130,'hipótese',34,f='YS')
    s+=rc(492,150,250,282,IN,18,6)+rc(530,340,174,92,T,14,0)+f'<circle cx="617" cy="240" r="58" fill="{P}" stroke="{T}" stroke-width="6"/>'+pa('M617 240L650 212',sw=9,st=O)+f'<circle cx="617" cy="240" r="9" fill="{T}"/>'+pa('M572 240H582M617 195V205M662 240H652',sw=6)+tx(617,322,'teste',34,f='YS')+pa('M560 150V104M676 150V104',sw=12)+f'<circle cx="560" cy="92" r="16" fill="{O}" stroke="{T}" stroke-width="5"/><circle cx="676" cy="92" r="16" fill="{V}" stroke="{T}" stroke-width="5"/>'
    s+=pa('M752 330C800 330 790 250 830 250M752 380C800 380 800 392 822 392',sw=6)
    s+=g(880,230,1,f'<circle r="50" fill="{V}" stroke="{T}" stroke-width="6"/>'+pa('M-22 2L-6 20L24 -16',sw=11))+g(880,372,1,f'<circle r="50" fill="{RO}" stroke="{T}" stroke-width="6"/>'+pa('M-18 -18L18 18M18 -18L-18 18',sw=11))
    return s+tx(480,560,'Os dois caminhos valem:',36,f='YS')+tx(480,606,'confirmar ou derrubar também é resultado',30,w=500)
def ilamp():return g(130,112,2.6,pa('M-13 24C-13 12 -31 4 -31 -18A31 31 0 0 1 31 -18C31 4 13 12 13 24Z',AM,4)+pa('M-7 22V2L-14 -8M7 22V2L14 -8M-7 2H7',sw=3)+rc(-14,24,28,16,P,4,4))
def ibola():return pa('M56 206H204L186 176H74Z',R,7)+f'<circle cx="130" cy="98" r="88" fill="{L}" stroke="{T}" stroke-width="8"/>'+pa('M78 70Q92 42 122 36',sw=9,st=P)+tx(130,130,'acho',52,f='YS')
def itubo():return g(70,0,1,pa('M34 12H106M46 12V84L4 190Q-4 222 30 222H110Q144 222 136 190L94 84V12',P,8)+pa('M26 142H114L134 190Q140 218 110 218H30Q0 218 6 190Z',O,5)+f'<circle cx="52" cy="182" r="10" fill="{AM}"/><circle cx="88" cy="166" r="7" fill="{AM}"/>')
# 3 objetivos
def co():
    s=f'<circle cx="150" cy="110" r="62" fill="{AM}" stroke="{T}" stroke-width="6"/>'+pa('M540 620L760 250L960 620Z',L,6)+pa('M0 620L480 78L900 620Z',IN,6)+pa('M480 78L374 198L424 178L462 220L512 176L548 206L592 222Z',P,6)
    s+=pa('M480 78V-14',sw=8)+pa('M480 -14L590 12L480 42Z',O,6)
    pts=[(196,560),(560,486),(388,390),(540,286)]
    s+=pa('M110 616C150 590 160 566 196 560C330 540 480 560 560 486C600 430 440 440 388 390C360 350 500 340 540 286C560 240 500 220 480 150',sw=8,st=AM,e='stroke-dasharray="3 18"')
    for i,((x,y),t) in enumerate(zip(pts,['identificar','comparar','entrevistar','relacionar'])):
        w=236;s+=pa(f'M{x-26} {y+4}L{x} {y-42}L{x+26} {y+4}Z',O,5)+pa(f'M{x} {y-42}L{x} {y+4}',sw=4)
        lx=x+40;s+=rc(lx,y-42,w,50,P,10,4)+tx(lx+w/2,y-7,t,31)
    return s+rc(604,-10,340,96,P,14)+tx(774,29,'objetivo geral:',28,w=500)+tx(774,66,'responder à pergunta',29)
def iband():return pa('M20 226L130 70L240 226Z',IN,7)+pa('M130 70V-2',sw=8)+pa('M130 -2L212 22L130 46Z',O,6)+pa('M130 70L96 118L120 110L132 126L150 108L164 118Z',P,5)
def inuv():return pa('M60 150C10 150 8 84 58 82C62 24 146 14 162 64C214 48 244 118 196 150Z',P,7)+tx(128,124,'tudo',46,f='YS')+pa('M80 184V214M130 184V226M180 184V214',sw=9,st=IN)
def imeta():return ''.join(f'<circle cx="124" cy="118" r="{r}" fill="{c}" stroke="{T}" stroke-width="7"/>' for r,c in((104,P),(72,O),(38,P),(12,T)))+pa('M124 118L226 16',sw=10)+pa('M226 16L222 -14M226 16L254 18',sw=8)
# 4 pdf
def pdf(x,y,r=0,c=P,s=1):return g(x,y,s,folha(150,176,rc(20,58,110,44,O,6,4)+tx(75,92,'PDF',34)+lin(22,126,104,s=6)+lin(22,148,74,s=6),d=36,f=c),r)
def cf():
    s=rc(0,606,960,20,'#8C5A3C',8);random.seed(3)
    for i in range(17):
        y=584-i*22;x=70+[0,14,-6,20,4,26,10,34,22,44,30,56,44,70,60,86,74][i]
        s+=rc(x,y,270,20,[P,LL,RO,AM,V][i%5],4,5)+pa(f'M{x+16} {y+10}H{x+80}',sw=4,st=O)
    s+=pdf(196,70,9)+pdf(120,40,-10,LL)
    pass
    s+=rc(478,232,400,268,T,18,0)+rc(500,254,356,212,LL,6,0)+pa('M440 502H916L944 584Q948 604 926 604H430Q408 604 412 584Z',P,6)+rc(610,560,136,24,LL,6,4)+pa('M470 526H886M462 544H894',sw=5,st=L)
    s+=pa('M570 306H628L644 326H786V436H570Z',AM,6)+tx(678,378,'para ler',34,f='YS')+tx(678,416,'387 arquivos',26,w=500)
    for x,y,r in((560,60,-14),(700,20,8),(820,96,18)):s+=pdf(x,y,r,s=.74)
    return s+pa('M620 200V224M740 176V224M850 218V228',sw=6,st=T,e='stroke-dasharray="2 12"')
def ipasta():return pa('M10 40H92L114 66H250V214H10Z',AM,8)+pdf(66,-8,-4,s=.8)+pa('M10 96H250V214H10Z',AM,8)+lin(36,176,90,s=9)
def itorre():return ''.join(rc(40+[0,16,-8,20,6,30,14][i],204-i*32,170,28,[P,LL,RO,AM,V][i%5],4,6) for i in range(7))+pa('M8 60L30 30M236 40L252 10M250 96L280 92',sw=8,st=O)
def ilido():return g(10,0,1,folha(190,226,''.join(lin(24,64+i*32,[136,142,110,126,70][i]) for i in range(5))+rc(20,114,120,28,O,4,0,e='opacity=".7"'),d=44))+g(206,176,1,f'<circle r="46" fill="{V}" stroke="{T}" stroke-width="7"/>'+pa('M-20 2L-5 18L22 -15',sw=11))
def cartas(l):return '<div class=l>'+'<div class=st>↓</div>'.join(f'<div class=q style="background:{c}"><small>{a}</small>{b}</div>' for a,b,c in l)+'</div>'
def cartas(l):
    z=len(l)>3;e='font-size:39px;padding:12px 32px 16px' if z else ''
    sv=f'<svg width=60 height=36 viewBox="0 0 60 36" style="display:block;margin:{"-19px" if z else "-14px"} auto">{pa("M12 6L30 26L48 6",sw=9,st="currentColor")}</svg>';h=''
    for i,(a,b,c) in enumerate(l):h+=('' if not i else '<div></div>' if a in('Antes','No artigo') else sv)+f'<div class=q style="background:{c};{e}"><small>{a}</small>{b}</div>'
    return f'<div class=l>{h}</div>'
def arq(l,c,t,ok):
    m=pa("M10 28L22 40L44 12",sw=9) if ok else pa("M12 12L42 42M42 12L12 42",sw=9)
    return f'<div class=q style="background:{c};padding-bottom:20px"><small style="display:flex;justify-content:space-between">{t}<svg width=54 height=54>{m}</svg></small>'+''.join(f'<div class=f>{x}</div>' for x in l)+'</div>'
def erro(a,ra,b,rb):
    def b_(c,m,t,r,f):return f'<div class=q style="background:{c};padding:46px 40px 50px"><div style="display:flex;gap:28px;align-items:flex-start"><svg width=76 height=76 viewBox="0 0 76 76" style="flex-shrink:0"><circle cx=38 cy=38 r=34 fill="{f}" stroke="{T}" stroke-width=5 />{m}</svg><div><b style="font-size:50px;line-height:1.16;display:block;font-weight:600">{t}</b><span class=z>{r}</span></div></div></div>'
    return '<div class=l style="gap:40px;margin-top:64px">'+b_(P,pa('M26 26L50 50M50 26L26 50',sw=9),a,ra,RO)+b_(P,pa('M22 40L34 52L55 26',sw=9),b,rb,V)+'</div>'
CSS='''<style>.q{{background:#fff;color:{T};border:5px solid {T};border-radius:18px;padding:18px 34px 22px;font-size:42px;line-height:1.18;font-weight:600;text-wrap:balance}}.q small{{display:block;font:34px YS;margin-bottom:4px}}.z{{display:block;font-size:39px;line-height:1.27;font-weight:500;margin-top:20px}}.f{{background:{P};border:4px solid {T};border-radius:10px;padding:10px 20px;margin-top:12px;font-size:35px}}.cab h1{{font-size:104px;white-space:nowrap}}.cab{{padding-right:150px!important}}</style>'''.format(T=T,P=P)
VI='VIEIRA, José Guilherme Silva. <b>Metodologia de pesquisa científica na prática</b>. Curitiba: Fael, 2010.'
J=[
(('pergunta',LL,'Metodologia','Dentro do tema mora<br>uma pergunta',cp,'“[...] o segredo do sucesso de um trabalho está na sua problematização” (Vieira, 2010, p. 55).','Tire uma camada de cada vez até chegar nela.',VI),
 ('Outro<br>exemplo',ilupa,cartas([('Tema','Redes sociais',L),('Recorte','Perfis de museus no Instagram',RO),('Contexto','Museus da minha cidade, em 2026',V),('Pergunta','Que tipo de post leva mais gente a visitar o museu?',O)])),
 ('O erro<br>comum',igig,erro('Qual a importância da educação?','É grande demais: cabe uma biblioteca inteira aí.','Por que estudantes que trabalham deixam o ensino noturno?','Tem quem, tem onde e dá para investigar.')),
 (ipeq,['Comece por um assunto que interessa a você','Escolha um lugar e uma época','Escreva a pergunta em uma ou duas frases','O objetivo geral é responder a ela'])),
(('hipotese',AM,'Metodologia','Hipótese é palpite<br>que aceita teste',ch,'Ela é uma “solução provisória para um determinado problema” (Marconi; Lakatos, 2003, p. 126).','','MARCONI, Marina de Andrade; LAKATOS, Eva Maria. <b>Fundamentos de metodologia científica</b>. 5. ed. São Paulo: Atlas, 2003.'),
 ('Veja um<br>exemplo',ilamp,cartas([('Pergunta','Por que estudantes que trabalham deixam a escola?',P),('Hipótese','Porque saem do trabalho depois que a aula começa',O),('Teste','Comparar os horários e as faltas de quem ficou e de quem saiu',V)])),
 ('O erro<br>comum',ibola,erro('A escola é muito importante para os jovens.','É uma opinião. Nenhum dado consegue mostrar que ela está errada.','Quem sai do trabalho depois das 18h falta mais às aulas.','É uma afirmação que os dados podem confirmar ou derrubar.')),
 (itubo,['Escreva como afirmação, sem ponto de interrogação','Ligue dois fatos, como horário e faltas','Pense no que mostraria que você errou','Nem toda pesquisa pede uma: converse na orientação'])),
(('objetivos',V,'Metodologia','O objetivo geral<br>é o pico da montanha',co,'Para achar os específicos: “O que terei que fazer para responder o problema de pesquisa?” (Vieira, 2010, p. 83).','',VI),
 ('Veja um<br>exemplo',iband,cartas([('Objetivo geral','Entender por que estudantes que trabalham deixam o ensino noturno',O),('Específicos','<div class=f>Identificar quem saiu e quando</div><div class=f>Comparar horários de trabalho e de aula</div><div class=f>Entrevistar estudantes que saíram</div><div class=f>Relacionar motivos e faltas</div>',L)])),
 ('O erro<br>comum',inuv,erro('Refletir sobre a educação e mudar a escola.','Ninguém sabe dizer quando isso ficou pronto.','Identificar os motivos de saída citados pelos estudantes.','Dá para saber o que fazer e quando terminou.')),
 (imeta,['Comece cada objetivo com um verbo','Prefira verbos que você consegue cumprir','Confira se eles, juntos, respondem à pergunta','Veja se cada um pode virar uma parte do texto'])),
(('pdf',L,'Leitura','Baixar o PDF não é<br>ler o artigo',cf,'Eco já avisava, na época das fotocópias: “a posse exime da leitura” (Eco, 2008, n.p.).','Guardar o arquivo dá a sensação de já ter lido.','ECO, Umberto. <b>Como se faz uma tese</b>. Tradução: Gilson Cesar Cardoso de Souza. 21. ed. São Paulo: Perspectiva, 2008.'),
 ('Arrume<br>a pasta',ipasta,'<div class=l style="gap:28px">'+arq(['download (17).pdf','artigo_final_2.pdf','sem título.pdf'],RO,'Você acha depois?',0)+arq(['2024 Silva evasão escolar.pdf','2025 Souza ensino noturno.pdf'],V,'Agora sim',1)+'</div>'),
 ('O erro<br>comum',itorre,erro('Baixar vinte artigos em uma tarde e não abrir nenhum.','A pasta cresce e a pesquisa continua no mesmo lugar.','Baixar um, ler e anotar antes do próximo.','No fim da semana, você tem poucos textos e muitas anotações.')),
 (ilido,['Leia o resumo antes de salvar','Dê ao arquivo um nome que diga algo','Escreva uma frase sobre cada texto lido','Só baixe outro depois de ler este'])),
]
def tela(d,ti,ic,corpo):
    base=html(d,2);i=base.index('<div class=h>');j=base.index('<div class=r>')
    defs='';cab=f'<div class="h cab"><h1>{ti}</h1><svg width=270 height=234 viewBox="0 0 270 234" style="overflow:visible;margin-top:44px">{ic()}</svg></div>'
    return base[:i]+CSS+cab+corpo+base[j:]
def telas(x):
    d,e,r,p=x;k.PR[d[0]]=p
    return [html(d,1),tela(d,*e),tela(d,*r),html(d,2).replace('<svg width=300 height=260','<svg style="margin-top:30px" width=280 height=243')]
if __name__=='__main__':
    o=Path(sys.argv[1]);o.mkdir(parents=True,exist_ok=True);tmp=Path('/tmp/j.html')
    with sync_playwright() as p:
        b=p.chromium.launch(args=['--allow-file-access-from-files']);pg=b.new_page(viewport=dict(width=1080,height=1920))
        for x in J:
            for i,h in enumerate(telas(x)):
                tmp.write_text(h);pg.goto(f'file://{tmp}');pg.evaluate('document.fonts.ready')
                print(x[0][0],i+1,pg.evaluate("(()=>{const r=document.querySelector('.r').getBoundingClientRect(),c=document.querySelector('.c,.l').getBoundingClientRect(),q=Math.max(...[...document.querySelectorAll('h1')].map(e=>{const g=document.createRange();g.selectNodeContents(e);return g.getBoundingClientRect().right}));return[document.body.scrollHeight,Math.round(r.top-c.bottom),Math.round(q)]})()"))
                pg.screenshot(path=str(o/f'{x[0][0]}-{i+1}.jpg'),type='jpeg',quality=93)
