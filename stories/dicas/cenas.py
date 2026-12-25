"""Icones (telas 2 a 4) e cenas (tela 1, area 960 x 640) das dicas."""
from janeiro import *
def ba(x,y,w,h,c,r=22,lado=1):
    px=x+(60 if lado>0 else w-60);return rc(x,y,w,h,c,r)+pa(f'M{px-20} {y+h-3}L{px-(10*lado)} {y+h+34}L{px+20} {y+h-3}',c,5)+rc(px-18,y+h-8,36,9,c,0,0)
def tl(x,y,ls,z=30,c=T,a='middle',f='IS',dy=None,w=600):return ''.join(tx(x,y+i*(dy or z*1.22),l,z,c,a,w,f) for i,l in enumerate(ls.split('|')))
def ci(x,y,r,c,sw=6):return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" stroke="{T}" stroke-width="{sw}"/>'
def ok(x,y,r=40,c=V):return ci(x,y,r,c)+pa(f'M{x-r*.45} {y+r*.05}L{x-r*.1} {y+r*.4}L{x+r*.48} {y-r*.32}',sw=r*.22)
def xis(x,y,r=40,c=RO):return ci(x,y,r,c)+pa(f'M{x-r*.36} {y-r*.36}L{x+r*.36} {y+r*.36}M{x+r*.36} {y-r*.36}L{x-r*.36} {y+r*.36}',sw=r*.22)
def fl(x,y,s=1,c='',r=0,cor=P):return g(x,y,s,folha(190,230,c or ''.join(lin(24,62+i*32,[136,142,120,142,80][i]) for i in range(5)),d=44,f=cor),r)
def seta(x,y,X,Y,c=T,sw=8):
    a=math.atan2(Y-y,X-x);return pa(f'M{x} {y}L{X} {Y}M{X-24*math.cos(a-.6):.0f} {Y-24*math.sin(a-.6):.0f}L{X} {Y}L{X-24*math.cos(a+.6):.0f} {Y-24*math.sin(a+.6):.0f}',sw=sw,st=c)
# icones 270x234
I={}
def ic(n):
    def f(q):I[n]=q;return q
    return f
I.update(lupa=ilupa,lamp=ilamp,bola=ibola,tubo=itubo,pasta=ipasta,torre=itorre,lido=ilido,meta=imeta,nuvem=inuv,lapis=lapis,marca=marca,banda=iband)
@ic('relogio')
def _():return ci(130,118,104,P,8)+pa('M130 52V118L172 146',sw=12,st=O)+pa('M130 24V36M130 200V212M36 118H48M212 118H224',sw=9)
@ic('cal')
def _():return rc(20,30,220,190,P,14,8)+pa('M20 84V44Q20 30 34 30H226Q240 30 240 44V84Z',O,8)+pa('M76 12V48M184 12V48',sw=11)+''.join(rc(44+i%4*46,104+i//4*50,30,30,[V,L,O,AM][i%4] if i in(1,3,6) else LL,5,4) for i in range(8))
@ic('mic')
def _():return rc(86,4,88,136,L,44,8)+pa('M58 96Q58 172 130 172Q202 172 202 96M130 172V216M84 220H176',sw=11)+pa('M104 50H156M104 76H156',sw=6)
@ic('balao')
def _():return ba(14,20,150,92,O)+ba(100,104,150,86,P,lado=-1)+lin(44,54,86)+lin(44,78,56)+lin(128,136,92)+lin(128,160,60)
@ic('livro')
def _():return g(130,116,2.5,s_livro())
@ic('placa')
def _():return pa('M130 14L240 204H20Z',AM,9)+pa('M130 78V136',sw=17)+ci(130,168,9,T,0)
@ic('lixo')
def _():return pa('M52 62L68 222H192L208 62Z',P,8)+pa('M36 62H224M98 60V34H162V60M100 92L106 194M160 92L154 194',sw=9)+fl(150,-26,.32,r=18)
@ic('cafe')
def _():return pa('M40 90H190V160Q190 216 130 216H100Q40 216 40 160Z',P,8)+pa('M190 108Q236 108 230 146Q222 174 188 170',sw=9)+pa('M82 66Q66 44 84 20M126 66Q110 44 128 20',sw=8,st=O)+pa('M56 116H174',sw=10,st='#8C5A3C')
@ic('graf')
def _():return pa('M24 10V216H246',sw=9)+rc(52,130,40,82,L,4)+rc(108,84,40,128,O,4)+rc(164,40,40,172,V,4)
@ic('aviao')
def _():return g(126,122,2.4,s_aviao())
@ic('tesoura')
def _():return pa('M78 176L204 18M182 176L56 18',sw=17)+ci(66,190,30,O,9)+ci(194,190,30,O,9)+ci(130,110,8,P,5)
@ic('carta')
def _():return rc(16,40,228,160,P,10,8)+pa('M16 48L130 134L244 48',sw=8)+ci(130,140,26,O,6)
@ic('regua')
def _():return g(40,150,1,rc(0,0,250,64,AM,6,8)+''.join(pa(f'M{22+i*26} 0V{34 if i%2 else 22}',sw=6) for i in range(9)),-28)
@ic('fone')
def _():return pa('M40 150V120A90 90 0 0 1 220 120V150',sw=16)+rc(20,136,52,82,O,16,8)+rc(188,136,52,82,O,16,8)
@ic('puzzle')
def _():return pa('M40 70H98Q80 26 122 26Q162 26 146 70H204V126Q244 108 244 148Q244 186 204 170V218H40Z',L,8)
@ic('copia')
def _():return fl(24,-6,.78,cor=LL)+fl(92,46,.78)
@ic('mudo')
def _():return I['balao']()+pa('M20 206L240 20',sw=14,st=O)
@ic('caixa')
def _():return pa('M20 96H240V216H20Z','#C98A66',8)+''.join(rc(44+i*16,44-i*6,150,90,[P,LL,RO,AM][i],5,5) for i in range(4))+pa('M10 104H250V216H10Z','#C98A66',8)+rc(90,136,80,36,P,4,5)
# cenas
def z_ideias():
    s=pa('M90 330C40 180 280 130 250 280C230 400 60 380 120 250C180 130 330 260 260 350C200 430 70 330 160 220C250 130 330 330 220 330C140 330 150 230 240 240C330 260 360 320 400 320',sw=16)+pa('M90 330C40 180 280 130 250 280C230 400 60 380 120 250C180 130 330 260 260 350C200 430 70 330 160 220C250 130 330 330 220 330C140 330 150 230 240 240C330 260 360 320 400 320',sw=8,st=O)
    for i,(a,c) in enumerate([('Leituras',AM),('Dados',V),('Argumento',RO),('Conclusão',P)]):y=70+i*136;s+=pa(f'M400 320C470 320 450 {y+46} 530 {y+46}',sw=16)+pa(f'M400 320C470 320 450 {y+46} 530 {y+46}',sw=8,st=O)+rc(530,y,380,92,c,14)+tx(720,y+60,a,40,f='YS')
    return s+tx(180,500,'na cabeça',38,f='YS')+tx(720,640,'no papel',38,f='YS')
def z_cal():
    s=rc(90,30,780,590,P,20,6)+pa('M90 146V50Q90 30 110 30H850Q870 30 870 50V146Z',O,6)+tx(480,108,'Meu semestre',54,f='YS')+''.join(pa(f'M{x} 6V60',sw=16) for x in(230,480,730))
    for i in range(20):
        x=124+i%5*146;y=176+i//5*108;c={2:V,3:V,6:L,7:L,8:L,11:RO,12:RO,17:AM,19:O}.get(i,P);s+=rc(x,y,128,90,c,10,4)
    for x,y,t in((342,234,'ler'),(480,342,'coletar'),(343,450,'escrever'),(480,558,'revisar'),(772,558,'enviar')):s+=tx(x,y,t,28)
    return s
def z_linha():
    s=g(270,0,2.2,folha(190,280,d=40))+tx(304,86,'Título: ver depois',30,a='start',f='YS')
    s+=pa('M304 136H620',sw=8,st=O,e='stroke-dasharray="4 18"')+tx(304,180,'(volto aqui depois)',28,c='#B34A1C',a='start',w=500)
    for i in range(8):s+=lin(304,232+i*42,[320,344,300,344,330,280,344,170][i],s=9)
    s+=pa('M490 508V544',sw=8,st=R)
    for x,y,r in((90,560,54),(180,590,40),(110,470,34),(820,580,50),(890,540,34)):s+=pa(f'M{x-r} {y}L{x-r*.5} {y-r*.8}L{x+r*.2} {y-r}L{x+r*.9} {y-r*.5}L{x+r} {y+r*.3}L{x+r*.3} {y+r*.8}L{x-r*.6} {y+r*.7}Z',LL,5)+pa(f'M{x-r*.5} {y-r*.8}L{x} {y}L{x+r*.9} {y-r*.5}M{x} {y}L{x+r*.3} {y+r*.8}',sw=4)
    return s+tl(130,330,'começos|perfeitos',32,f='YS')
def z_fichas():
    s=''
    for i,(t,c) in enumerate([('Autor',L),('Assunto',V),('Minha dúvida',RO),('Citação + página',AM)]):s+=rc(150+i*30,40+i*92,600,300,c,12)+tx(184+i*30,94+i*92,t,40,a='start',f='YS')+pa(f'M{150+i*30} {114+i*92}H{750+i*30}',sw=4)
    return s+pa('M90 430H870L840 630H120Z','#C98A66',6)+rc(380,490,200,70,P,8)+tx(480,538,'Leituras',36,f='YS')
def z_letreiro():
    s=rc(60,60,840,300,T,24,0)+rc(100,100,760,220,P,10,0)+tl(480,186,'Entre o crachá e o caderno:|estudantes do ensino noturno',46,f='YS',dy=66)
    for i in range(20):s+=ci(82+i*42,80,9,AM,0)+ci(82+i*42,340,9,AM,0)
    s+=pa('M160 360V620M800 360V620',sw=16)+rc(330,400,300,220,O,10)+rc(380,440,200,180,R,6)+pa('M480 440V620',sw=5)
    return s+tl(246,470,'chama|atenção',31,f='YS')+tl(714,470,'diz do|que trata',31,f='YS')
def z_porta():
    s=rc(300,10,360,610,'#8C5A3C',10,6)+rc(330,40,300,580,T,4,0)+fl(400,150,1.1,cor=P)+tx(505,470,'artigo',34,P,f='YS')
    s+=pa('M330 40L150 96V640L330 620Z',O,6)+rc(172,196,128,96,P,6)+tx(236,255,'resumo',30)+ci(300,370,13,AM,5)
    for i,(t,y) in enumerate([('Sobre o quê?',90),('Como fez?',230),('O que achou?',370),('E daí?',510)]):s+=ba(690,y,250,76,[AM,V,RO,LL][i])+tx(815,y+50,t,31)
    return s
def z_corte():
    s=fl(40,20,2.3,' ',0)+''.join('' for _ in '1')
    for i,(a,b) in enumerate([('É importante destacar que',1),('os estudantes',0),('de fato realmente',1),('faltam mais',0),('no sentido de que',1),('às sextas.',0)]):
        y=150+i*66;w=[384,220,268,190,268,160][i];s+=tx(80,y,a,29,a='start',c=T)+(pa(f'M74 {y-10}H{80+w}',sw=8,st=O) if b else '')
    return s+seta(500,300,590,300)+rc(620,200,320,200,V,18)+tl(780,276,'Os estudantes faltam|mais às sextas.',29,dy=44)+tx(780,160,'17 palavras viram 6',32,f='YS')+g(640,440,.75,I['tesoura']())
def z_entre():
    s=''
    for x,c,h in((230,IN,T),(730,O,'#8C5A3C')):s+=pa(f'M{x-130} 640V540Q{x-130} 440 {x} 440Q{x+130} 440 {x+130} 540V640Z',c,6)+ci(x,340,82,AM if x<400 else '#C98A66')+pa(f'M{x-82} 330Q{x-80} 252 {x} 252Q{x+80} 252 {x+82} 330Q{x+40} 290 {x} 292Q{x-40} 290 {x-82} 330Z',h,4)+pa(f'M{x-34} 346q8 8 16 0M{x+18} 346q8 8 16 0M{x-12} 376q12 10 24 0',sw=5)
    return s+ba(40,40,330,130,P)+tl(205,94,'Me conta como é|um dia seu?',32)+ba(450,20,480,170,V,lado=-1)+lin(490,70,380)+lin(490,106,400)+lin(490,142,300)+rc(430,570,100,64,P,10)+ci(462,602,15,O,5)+lin(488,594,28,s=5)+lin(488,610,28,s=5)
def z_quest():
    s=rc(30,20,430,600,P,18,6)+rc(500,20,430,600,P,18,6)+rc(30,20,430,90,V,18,6)+rc(500,20,430,90,AM,18,6)+tx(245,80,'Aberta',42,f='YS')+tx(715,80,'Fechada',42,f='YS')
    s+=tl(66,166,'O que faz você|faltar às aulas?',34,a='start',dy=44)+''.join(pa(f'M66 {290+i*60}H424',sw=4,st=L) for i in range(5))+pa('M70 280q20 -30 40 0t40 0t40 0t40 0t40 0t40 0t40 0M70 340q20 -30 40 0t40 0t40 0t40 0t40 0',sw=6,st=R)
    s+=tl(536,166,'Quantas vezes você|faltou neste mês?',34,a='start',dy=44)
    for i,t in enumerate(['nenhuma','até três','mais de três']):y=270+i*90;s+=rc(540,y,50,50,O if i==1 else P,8)+(pa(f'M552 {y+26}L563 {y+38}L580 {y+13}',sw=7) if i==1 else '')+tx(612,y+38,t,34,a='start',w=500)
    return s+tx(245,592,'traz histórias',31,f='YS')+tx(715,592,'dá para contar',31,f='YS')
def z_bino():
    s=''
    for x,c in((250,V),(710,AM)):s+=ci(x,250,216,T,0)+ci(x,250,190,c,6)
    s+=rc(430,200,100,90,T,10,0)
    for i in range(6):x=150+i%3*100;y=180+i//3*130;s+=ci(x,y,26,[P,O,L][i%3],5)+pa(f'M{x-36} {y+66}Q{x-34} {y+30} {x} {y+30}Q{x+34} {y+30} {x+36} {y+66}Z',[P,O,L][i%3],5)
    s+=rc(610,130,200,240,P,10)+''.join(lin(634,170+i*40,[150,120,150,90,130][i]) for i in range(5))
    return s+tx(250,530,'o que acontece',38,f='YS')+tx(710,530,'o que você anota',38,f='YS')+tx(480,600,'hora, lugar e quem estava ali',32,w=500)
def z_virg():
    s=''
    for x,c,a,b in((40,O,'Não, espere!','Alguém pede para esperar'),(510,V,'Não espere!','Alguém manda ir embora')):s+=pa(f'M{x+205} 330V600',sw=22)+pa(f'M{x+205} 330V600',sw=10,st='#C98A66')+rc(x,120,410,210,c,22,7)+tx(x+205,246,a,56,f='YS')+rc(x+8,366,394,58,P,12)+tx(x+205,405,b,30)
    return s+ci(480,70,52,P)+tx(480,92,',',120,O,f='YS')
def z_lata():
    s=pa('M200 330Q340 420 480 330Q620 420 760 330',sw=6)
    for x,c,t,b in((130,L,'Freire','escreveu'),(480,AM,'Silva','citou Freire'),(830,O,'Você','leu só Silva')):s+=rc(x-76,240,152,170,c,16,6)+f'<ellipse cx="{x}" cy="244" rx="76" ry="20" fill="{P}" stroke="{T}" stroke-width="6"/>'+tx(x,350,t,40,f='YS')+tx(x,462,b,32,w=500)
    s+=ba(20,50,240,110,P)+lin(50,88,180)+lin(50,118,150)+ba(360,50,240,110,P)+lin(390,88,180)+lin(390,118,90)+ba(700,50,240,110,P,lado=-1)+tx(820,128,'?',74,O,f='YS')
    return s+rc(170,520,620,90,P,16)+tx(480,578,'(Freire, 1996 apud Silva, 2020)',34).replace('apud','<tspan font-style="italic">apud</tspan>')
def z_para():
    s=ba(30,60,390,250,L)+tl(225,130,'“A escola noturna|recebe quem já|trabalhou o dia|inteiro.”',34,dy=46)+ba(540,60,390,250,V,lado=-1)+tl(735,130,'Quem estuda à|noite chega à aula|depois de uma|jornada (Silva, 2020).',34,dy=46)
    return s+seta(430,190,530,190)+g(480,470,1.5,s_lamp())+tx(225,400,'as palavras dela',32,f='YS')+tx(735,400,'as suas palavras',32,f='YS')+tx(480,600,'a ideia continua sendo dela',34,f='YS')
def s_lamp():return pa('M-13 24C-13 12 -31 4 -31 -18A31 31 0 0 1 31 -18C31 4 13 12 13 24Z',AM,5)+pa('M-7 22V2L-14 -8M7 22V2L14 -8M-7 2H7',sw=4)+rc(-14,24,28,14,P,4,5)
def z_voz():
    s=fl(60,90,2)+pa('M560 330Q520 200 640 160Q790 130 810 280Q820 370 750 410Q720 440 720 500Q700 590 620 560',AM,8)+pa('M610 330Q590 230 670 220Q750 220 750 300Q740 350 690 360Q660 370 670 420',sw=8)
    return s+''.join(pa(f'M{470+i*34} {250-i*26}Q{500+i*34} 320 {470+i*34} {390+i*26}',sw=10,st=[O,R][i%2]) for i in range(2))+tx(250,620,'o olho pula',36,f='YS')+tx(690,640,'o ouvido tropeça',36,f='YS')
def z_chave():
    s=''
    for i,(t,c,h) in enumerate([('Revista A',L,'quadrado'),('Revista B',V,'encaixe'),('Revista C',RO,'círculo')]):
        x=30+i*312;s+=rc(x,20,276,350,c,12,6)+tx(x+138,84,t,38,f='YS')+pa(f'M{x} 108H{x+276}',sw=5);cy=230
        s+=[rc(x+78,cy-60,120,120,T,0,0),pa(f'M{x+138} {cy-76}L{x+214} {cy+60}H{x+62}Z',T,4),ci(x+138,cy,66,T,0)][i]
    return s+pa('M480 420L566 574H394Z',O,7)+tx(480,556,'artigo',30,f='YS')+pa('M480 404V384',sw=9,st=O)+ok(640,500,36)+xis(320,500,36)+tx(480,626,'o texto pode ser bom e a porta, errada',32,w=500)
def z_norma():
    s=g(330,20,1,folha(330,470,rc(56,66,218,40,LL,4,3)+''.join(lin(56,146+i*40,[218,218,190,218,218,160,218][i],s=8) for i in range(7)),d=60))
    s+=pa('M300 20V490M284 20H316M284 490H316',sw=6,st=O)+tl(272,240,'número|de páginas',32,a='end')+pa('M330 526H660M330 510V542M660 510V542',sw=6,st=O)+tx(495,586,'margens e espaço',32)
    return s+pa('M680 250H730',sw=6,st=O)+tl(748,240,'fonte e|tamanho',32,a='start')+pa('M680 420H730',sw=6,st=O)+tl(748,410,'modelo de|referências',32,a='start')
def z_parecer():
    s=fl(300,30,1.9)
    for x,y,c,t in((20,60,AM,'Explique|o método'),(20,320,V,'Cite estudos|recentes'),(680,60,RO,'Encurte a|introdução'),(680,320,O,'Gostei do|argumento')):s+=ba(x,y,260,140,c,lado=1 if x>300 else -1)+tl(x+130,y+62,t,33,dy=42)
    return s+tx(480,560,'Leia hoje. Responda amanhã.',40,f='YS')
def z_balanca():
    s=pa('M480 90V560M340 580H620',sw=16)+pa('M160 170L800 170',sw=14)+ci(480,90,24,O)
    for x in(160,800):s+=pa(f'M{x} 170L{x-110} 400M{x} 170L{x+110} 400',sw=5)+pa(f'M{x-140} 400H{x+140}Q{x+120} 470 {x} 470Q{x-120} 470 {x-140} 400Z',L,6)
    s+=pa('M110 400V270H210V400M96 400H224M96 262H224L160 214Z',P,6)+pa('M136 282V390M160 282V390M184 282V390',sw=6)+rc(752,230,96,168,T,16,0)+rc(762,250,76,122,V,4,0)+tx(800,326,'#',56,f='YS')
    return s+tx(160,530,'clássico',38,f='YS')+tx(800,530,'atual',38,f='YS')+tx(480,632,'o mesmo cuidado para os dois',34,w=500)
def z_ice():
    s=pa('M0 230Q40 210 80 230T160 230T240 230T320 230T400 230T480 230T560 230T640 230T720 230T800 230T880 230T960 230V640H0Z',IN,0)+pa('M370 226L440 60L530 30L610 226Z',P,6)+pa('M300 236H690L760 400L600 600L430 620L250 440Z',LL,6)+tx(490,186,'cultura',38,f='YS')
    s+=tl(500,310,'modo de vida',34)+tl(500,380,'produção artística',34)+tl(500,450,'saber acumulado',34)+tl(500,520,'cultivo da terra',34)
    return s+tl(150,120,'o que você|lê',34,f='YS')+tl(120,520,'o que ela|pode dizer',34,P,f='YS')
def z_ponte():
    s=pa('M0 430H250V640H0Z',V,6)+pa('M710 430H960V640H710Z',AM,6)+pa('M230 430Q480 300 730 430',sw=40)+pa('M230 430Q480 300 730 430',sw=26,st=O)+''.join(pa(f'M{300+i*72} {402-[0,20,30,30,20,0][i]}V{330-[0,20,30,30,20,0][i]}',sw=8) for i in range(6))+pa('M300 330Q480 270 660 330',sw=8)
    s+=g(20,170,1,I['graf']())+itorre_em(700,180)+tl(125,520,'seus|resultados',36,f='YS')+tl(835,520,'outros|estudos',36,f='YS')+tx(480,250,'discussão',44,f='YS')
    return s
def itorre_em(x,y):return g(x,y,1,itorre())
def z_estante():
    s=''
    for y,t,l in((40,'Por autor: vira lista',[('Silva',P),('Souza',P),('Lima',P),('Costa',P)]),(350,'Por ideia: vira argumento',[('trabalho',O),('transporte',V),('acolhimento',RO)])):
        s+=tx(480,y+6,t,40,f='YS')+rc(90,y+224,780,22,'#8C5A3C',6);n=len(l);w=720/n
        for i,(q,c) in enumerate(l):s+=rc(120+i*w,y+44,w-18,180,c,8)+tx(120+i*w+(w-18)/2,y+(146 if n==4 else 104),q,34 if n==4 else 33,f='YS')+('' if n==4 else ''.join(rc(134+i*w+j*(w-46)/3,y+134,(w-46)/3-10,74,P,4,4) for j in range(3)))
    return s
def z_fig():
    s=rc(180,20,600,560,P,14,6)+tx(480,84,'Faltas por mês, 2026',38,f='YS')+pa('M270 130V440H700',sw=7)
    for i,(h,m) in enumerate([(90,'mar.'),(150,'abr.'),(120,'mai.'),(230,'jun.')]):s+=rc(300+i*98,436-h,66,h,O if i==3 else L,5)+tx(333+i*98,476,m,28,w=500)
    s+=tx(480,546,'Fonte: elaboração própria.',28,w=500)
    for x,y,t,X,Y in((86,60,'título',226,74),(86,270,'escala',256,280),(874,200,'destaque',686,214),(874,540,'fonte',690,538)):s+=tx(x,y+10,t,34,f='YS')+pa(f'M{x+(56 if x<200 else -76)} {y}L{X} {Y}',sw=6,st=O)
    return s
def z_poster():
    s=pa('M480 -4L400 40H560Z',sw=7)+rc(200,36,560,430,P,8,7)+rc(200,36,560,84,O,8,7)+tx(480,94,'Título que se lê de longe',36,f='YS')
    s+=rc(226,140,240,140,LL,6,4)+tx(346,218,'pergunta',31)+rc(226,298,240,146,V,6,4)+tx(346,380,'método',31)+g(520,150,.8,I['graf']())+tx(616,380,'resultado',31)+lin(520,416,200)
    for x,c in((160,IN),(400,AM),(620,RO),(840,L)):s+=ci(x,520,38,c)+pa(f'M{x-66} 640Q{x-66} 566 {x} 566Q{x+66} 566 {x+66} 640Z',c,6)
    return s
def z_tempo():
    s='';cx,cy,r=330,310,280;a=-90
    for v,c,t in((15,AM,'pergunta'),(20,L,'método'),(40,O,'resultados'),(25,V,'conversa')):
        b=a+v*3.6;A,B=math.radians(a),math.radians(b);s+=pa(f'M{cx} {cy}L{cx+r*math.cos(A):.0f} {cy+r*math.sin(A):.0f}A{r} {r} 0 0 1 {cx+r*math.cos(B):.0f} {cy+r*math.sin(B):.0f}Z',c,7);M=(A+B)/2;s+=tx(cx+178*math.cos(M),cy+178*math.sin(M)+10,t,31);a=b
    s+=ci(cx,cy,20,T,0)+rc(660,90,290,190,P,12,6)+tl(805,170,'15 min',62,f='YS')+tx(805,236,'e nem um a mais',30,w=500)+pa('M805 280V330M740 330H870',sw=9)
    return s+tl(805,420,'Guarde tempo|para as perguntas',35,f='YS',dy=46)
def z_poltrona():
    s=pa('M260 330Q260 210 400 210H560Q700 210 700 330V400H260Z',IN,7)+rc(290,380,380,120,L,20,7)+rc(200,330,100,220,IN,40,7)+rc(660,330,100,220,IN,40,7)+pa('M250 550V600M710 550V600',sw=14)+g(480,350,1.9,s_livro())
    s+=pa('M850 600V150M800 604H900',sw=12)+pa('M780 150L820 50H880L920 150Z',AM,7)+f'<path d="M780 150L700 420H1000L920 150Z" fill="{AM}" opacity=".3"/>'
    return s+rc(40,470,130,20,'#8C5A3C',6)+pa('M105 490V600M70 604H140',sw=10)+g(52,366,.42,I['cafe']())+tl(150,110,'Onde?|A que horas?|Com barulho?',36,a='middle',f='YS',dy=50)
def z_vela():
    s=f'<circle cx="300" cy="80" r="130" fill="url(#lz)"/>'+pa('M300 20Q350 80 300 126Q250 80 300 20Z',O,6)+pa('M300 126V160',sw=8)+rc(220,160,160,430,P,10,7)+pa('M220 180Q250 250 262 190Q280 230 300 180',LL,5)+pa('M150 590H450L420 636H180Z',AM,7)
    for y,t,c in((250,'texto pronto',V),(370,'descanso',L),(490,'revisão',AM),(590,'prazo',O)):s+=pa(f'M380 {y}H520',sw=6)+rc(520,y-38,360,72,c,12)+tx(700,y+12,t,38,f='YS')
    return s
def z_amigo():
    s=pa('M80 470H880V500H80Z','#C98A66',6)+pa('M160 500V640M800 500V640',sw=14)+fl(390,190,1.1,r=-3)+g(120,330,.6,I['cafe']())+g(690,330,.6,I['cafe']())
    return s+ba(30,60,330,140,V)+tl(195,118,'Aqui eu me perdi.|O que quer dizer?',33,dy=44)+ba(610,40,320,140,AM,lado=-1)+tl(770,98,'Boa! Vou|reescrever.',35,dy=46)
def z_trilha():
    s=pa('M40 600C300 600 160 420 420 420C680 420 520 220 760 220C860 220 880 160 880 110',sw=58)+pa('M40 600C300 600 160 420 420 420C680 420 520 220 760 220C860 220 880 160 880 110',sw=46,st=AM)+pa('M40 600C300 600 160 420 420 420C680 420 520 220 760 220C860 220 880 160 880 110',sw=6,st=P,e='stroke-dasharray="22 20"')
    for x,y,t,c in((230,480,'fontes',V),(460,350,'dados',L),(690,196,'passos',RO)):s+=pa(f'M{x} {y}V{y-110}',sw=12)+rc(x-90,y-170,180,74,c,10)+tx(x,y-122,t,36,f='YS')
    return s+g(800,-30,.7,iband())+tl(730,490,'Quem vier depois|refaz o caminho|e segue adiante',36,f='YS',dy=50)
def z_ritmo():
    s=''
    for i,h in enumerate([90,330,120,60,260,390,150,80,300,110]):s+=rc(40+i*90,440-h,66,h,[O,L,V,AM][i%4],8)
    return s+pa('M20 456H940',sw=8)+tl(480,520,'Frase curta. Depois uma mais longa, que respira|e leva o leitor adiante. Outra curta.',34,dy=48,w=500)
def z_mesa():
    s=ci(480,330,190,'#C98A66',7)+fl(405,240,.8)
    for x,y,t,c in((480,64,'autoria',O),(170,520,'parecer',V),(790,520,'edição',L)):s+=ci(x,y,62,c)+tx(x if y>300 else x+140,y+(112 if y>300 else -10),t,38,f='YS')+pa(f'M{x-22} {y-10}H{x+22}M{x-22} {y+10}H{x+10}',sw=7)
    return s+pa('M600 110Q740 200 790 420M700 580Q480 660 270 580M170 420Q220 200 360 110',sw=8,st=R,e='stroke-dasharray="4 20"')
def z_teclas():
    s=''
    for x,y,t,c,w in((40,60,'Ctrl',P,250),(330,60,'C',P,180),(40,290,'Ctrl',P,250),(330,290,'V',P,180)):s+=rc(x,y+16,w,190,T,24,0)+rc(x,y,w,184,c,24,6)+tx(x+w/2,y+118,t,72,f='YS')
    s+=pa('M560 270H640M600 230V310',sw=16)+rc(700,140,230,260,T,24,0)+rc(700,120,230,254,O,24,6)+tx(815,290,'“ ”',120,f='YS')+tl(815,470,'aspas, autoria|e página',36,f='YS',dy=48)
    return s+tx(275,590,'só isso é plágio',38,f='YS')
