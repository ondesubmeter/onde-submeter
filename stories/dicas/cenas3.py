"""Ilustracoes de julho a setembro de 2027."""
from cenas2 import *
def lap(x,y,w=360,h=240,c='',f=LL):return rc(x,y,w,h,T,16,0)+rc(x+20,y+20,w-40,h-44,f,6,0)+pa(f'M{x-34} {y+h}H{x+w+34}L{x+w+56} {y+h+46}H{x-56}Z',P,6)+c
def onda(y,c,h=None):return pa(f'M0 {y}Q40 {y-20} 80 {y}'+''.join(f'T{80*k} {y}' for k in range(2,13))+'V640H0Z',c,0)
@ic('bussola')
def _():return ci(130,118,102,P,9)+ci(130,118,78,LL,5)+pa('M130 56L152 118H108Z',O,6)+pa('M130 180L152 118H108Z',P,6)+ci(130,118,9,T,0)
@ic('camera')
def _():return rc(16,62,228,150,L,18,8)+rc(84,34,92,34,L,8,8)+ci(130,138,56,P,8)+ci(130,138,32,O,6)+ci(216,86,9,AM,4)
@ic('mala')
def _():return pa('M92 70V40Q92 24 108 24H152Q168 24 168 40V70',sw=13)+rc(20,70,220,142,O,16,8)+pa('M70 70V212M190 70V212',sw=8)
@ic('planta')
def _():return pa('M76 140H184L168 220H92Z',MC,8)+pa('M130 140V70',sw=9)+pa('M130 96Q70 100 60 40Q120 36 130 96Z',V,7)+pa('M130 80Q186 84 202 24Q142 22 130 80Z',V,7)
@ic('nuvemok')
def _():return pa('M66 180C6 178 8 106 62 104C68 34 164 24 184 88C242 74 268 154 212 180Z',L,8)+pa('M96 128L122 154L170 98',sw=14)
@ic('etiqueta')
def _():return pa('M20 118L104 36H240V200H104Z',AM,8)+ci(104,118,14,P,6)+lin(140,92,72,s=9)+lin(140,122,72,s=9)+lin(140,152,44,s=9)
@ic('presente')
def _():return rc(36,96,188,124,L,6,8)+rc(22,62,216,42,O,6,8)+pa('M130 62V220',sw=20)+pa('M130 62C90 10 50 30 82 58ZM130 62C170 10 210 30 178 58Z',O,7)
@ic('apito')
def _():return pa('M30 96H150Q236 96 236 154Q236 212 176 212Q120 212 116 150H30Z',O,8)+ci(176,154,24,P,7)+pa('M60 60L48 34M96 56V26M132 60L146 34',sw=9)
@ic('porta')
def _():return rc(60,10,140,208,MC,4,8)+rc(82,34,96,70,AM,3,5)+ci(178,130,9,P,5)+pa('M30 220H232',sw=9)
@ic('volume')
def _():return pa('M20 90H64L128 36V200L64 146H20Z',O,8)+pa('M160 84Q184 118 160 152M192 58Q236 118 192 178',sw=12)
@ic('gps')
def _():return rc(66,2,128,216,T,22,0)+rc(80,24,100,164,V,6,0)+pa('M96 176Q92 130 130 120T158 60',sw=9,st=O)+g(136,20,.42,pino(O))
@ic('onibus')
def _():return rc(14,40,234,140,O,20,8)+rc(34,62,54,48,P,5,6)+rc(104,62,54,48,P,5,6)+rc(174,62,54,48,P,5,6)+ci(72,184,24,P,9)+ci(190,184,24,P,9)
@ic('papagaio')
def _():return pa('M96 200Q60 90 130 40Q200 30 196 110Q196 180 130 206Z',V,8)+pa('M118 96Q90 160 122 196Q160 160 156 106Z',O,6)+pa('M190 66Q236 74 222 118Q206 110 194 100Z',AM,7)+ci(162,76,9,T,0)+pa('M100 196L78 232M60 222H232',sw=9)
def w_halter():
    s=''
    for x,t,c,b in((250,'ler',L,V),(710,'escrever',O,AM)):s+=pa(f'M{x-150} 250H{x+150}',sw=26)+pa(f'M{x-150} 250H{x+150}',sw=12,st=P)+''.join(rc(x+d,170+e,44,160-2*e,q,8,6) for d,e,q in((-190,0,c),(-140,24,b),(96,24,b),(146,0,c)))+tx(x,410,t,52,f='YS')
    return s+tl(480,520,'um braço só|entorta',42,f='YS',dy=54)
def w_estrelas():
    p=[(150,420),(270,250),(420,310),(540,150),(700,210),(820,90),(760,380)];s=rc(40,20,880,470,T,24,0)
    random.seed(9)
    for i in range(34):s+=f'<circle cx="{random.randint(60,900)}" cy="{random.randint(40,470)}" r="{random.choice([2,3])}" fill="{P}" opacity=".6"/>'
    s+=pa('M'+'L'.join(f'{x} {y}' for x,y in p[:6])+'M700 210L760 380',sw=6,st=O)+''.join(ci(x,y,15,AM,0) for x,y in p)
    return s+tl(480,560,'os fatos são estrelas:|quem desenha a figura é você',38,f='YS',dy=50)
def w_carroca():
    s=pa('M40 470H920',sw=8)
    for x,t,ok_ in((60,'certo',1),(520,'ao contrário',0)):
        h,c=(x+230,x+20) if ok_ else (x+10,x+200)
        s+=rc(c,310,170,90,O,8,6)+ci(c+40,430,38,P,8)+ci(c+130,430,38,P,8)+tx(c+85,366,'publicar',34,f='YS')
        s+=pa(f'M{h} 330Q{h} 290 {h+40} 290H{h+100}L{h+126} 226L{h+176} 246L{h+186} 276L{h+146} 286L{h+130} 350V466H{h+106}V380H{h+34}V466H{h+10}Z',MC,6)+pa(f'M{h+126} 226L{h+104} 286',sw=12)+ci(h+146,254,5,T,0)+tx(h+66,346,'pesquisar',26)
        s+=(pa(f'M{c+170} 350H{h}',sw=6) if ok_ else pa(f'M{h+130} 340L{c} 350',sw=6))+(ok(x+190,140,46) if ok_ else xis(x+190,140,46))
    return s+tx(480,560,'primeiro o que puxa',42,f='YS')
def w_estatua():
    s=rc(330,470,300,110,MC,6,7)+pa('M400 470V300L380 220L430 90L560 70L600 190L570 300L580 470Z',LL,7)+pa('M400 300L470 340L430 400M560 70L520 180L600 190M430 90L470 190L380 220',sw=5,st=L)
    s+=ci(488,150,52,AM)+pa('M466 146q6 6 12 0M496 146q6 6 12 0M476 172q12 10 24 0',sw=5)+pes(200,300,1.3,MC,O)+pa('M286 380L370 330M356 306L396 330',sw=16)+pa('M380 300L420 280',sw=12,st=O)
    for x,y in((250,560),(670,550)):s+=pa(f'M{x} {y}l24 -18l20 22l-22 16Z',LL,5)
    return s+ba(650,90,280,130,V,lado=-1)+tl(790,146,'Já dá para|ver o rosto.',34,dy=42)+tx(480,632,'boa o bastante para mostrar',38,f='YS')
def w_foco():
    s=rc(70,60,820,470,P,24,7)+pa('M70 530V360L250 250L400 370L560 220L890 420V530Z',L,0)+pes(480,250,1.35,r=O)+''.join(pes(x,300,.9,LL,LL,L) for x in(210,750))
    s+=pa('M350 210V150H410M610 210V150H550M350 420V480H410M610 420V480H550',sw=14,st=O)+rc(70,60,820,470,'none',24,9)+ci(130,110,14,O,0)+tx(160,122,'foco',36,a='start',f='YS')
    return s+tx(480,600,'uma pessoa, um lugar, um motivo'.replace('uma pessoa, um lugar, um motivo','o resto fica no fundo'),40,f='YS')
def w_cracha():
    s=pa('M330 0L440 110M630 0L520 110',sw=16,st=R)+rc(230,110,500,370,P,24,8)+rc(230,110,500,110,O,24,8)+tx(480,184,'Olá! Meu nome é',44,f='YS')+tx(480,320,'evasão',84,f='YS')+tl(480,390,'aqui, quer dizer: sair da escola|antes do fim do ano',31,w=500,dy=42)
    return s+pes(110,330,1.1)+pes(850,330,1.1,MC,V)+tx(480,570,'apresente a palavra antes de conversar com ela',36,f='YS')
def w_mala():
    s=pa('M120 340H800V580H120Z',O,8)+pa('M120 340L180 200H860L800 340Z',O,8)+pa('M170 340L210 230H820L780 340Z',AM,5)+rc(400,320,120,44,P,8,6)
    for x,y,r,t,c in((230,130,-14,'artigo',P),(390,70,6,'aulas',V),(560,80,-5,'evento',L),(720,130,12,'parecer',RO)):s+=g(x,y,1,rc(-76,-50,152,170,c,8,6)+tx(0,20,t,34,f='YS'),r)
    return s+pes(870,470,.9,MC,IN)+tx(460,480,'esta semana',46,f='YS')
def w_semente():
    s=rc(0,300,960,340,MC,0,0)+pa('M0 300H960',sw=8)
    for i,(x,t) in enumerate([(130,'ler'),(370,'caminhar'),(610,'anotar'),(850,'escrever')]):
        s+=ci(x,400,22,AM)+(pa(f'M{x} 420V{450+i*22}'+(f'M{x} 440L{x-30} {470+i*10}M{x} 446L{x+30} {476+i*10}' if i>0 else ''),sw=7,st=P))+(pa(f'M{x} 378V{300-i*62}',sw=9) if i>0 else '')+tx(x,610,t,34,P,f='YS')
        if i>0:s+=pa(f'M{x} {316-i*62}Q{x-56} {310-i*62} {x-62} {262-i*62}Q{x-6} {262-i*62} {x} {316-i*62}Z',V,6)+pa(f'M{x} {316-i*62}Q{x+56} {310-i*62} {x+62} {262-i*62}Q{x+6} {262-i*62} {x} {316-i*62}Z',V,6)
    return s+tl(250,60,'embaixo da terra|também se trabalha',38,f='YS',dy=50)
def w_retratos():
    s=pa('M0 560H960',sw=8)
    for x,c,p,t,u in((40,O,AM,'Paulo Freire','educador'),(350,V,MC,'Maria Silva','quem?'),(660,L,'#5E3B28','Lélia Gonzalez','antropóloga')):s+=rc(x,40,260,300,MD,6,7)+rc(x+24,64,212,252,c,4,5)+pes(x+130,170,.98,p,P)+rc(x+10,370,240,96,P,8,6)+tx(x+130,412,t,31,f='YS')+tx(x+130,448,u,28,O if u=='quem?' else T,w=600)
    return s+tx(480,520,'uma linha basta para apresentar',36,f='YS')
def w_massa():
    s=rc(40,250,420,250,AM,60,7)+''.join(ci(80+(i*83)%340,290+(i*57)%170,8,MC,3) for i in range(14))+tx(250,390,'dados',52,f='YS')
    e=lambda x,y,r,c,w:pa('M'+'L'.join(f'{x+(r if k%2==0 else r*.48)*math.sin(k*math.pi/5):.0f} {y-(r if k%2==0 else r*.48)*math.cos(k*math.pi/5):.0f}' for k in range(10))+'Z',c,w)
    s+=e(480,130,110,'none',18)+pa('M480 130m-109 0',sw=0)+tx(610,130,'teoria',42,a='start',f='YS')+seta(560,360,640,360,O,11)
    for x,y in((740,300),(860,420),(720,500)):s+=e(x,y,76,MC,6)+ci(x-10,y+4,5,T,0)+ci(x+14,y-6,5,T,0)
    return s+tx(480,600,'sem forma, a massa é só massa',40,f='YS')
def w_backup():
    s=''
    for x,t,i_ in((160,'no computador',0),(480,'em um pen drive',1),(800,'na nuvem',2)):
        s+=rc(x-140,60,280,330,[L,AM,V][i_],20,6)+tx(x,360,t,31,f='YS')
    s+=lap(92,150,136,96)+g(480,200,1,rc(-46,-70,92,150,O,10,6)+rc(-30,-110,60,44,P,3,6)+ci(0,10,14,P,5))+g(690,100,.85,I['nuvemok']())
    s+=pa('M480 460C300 420 260 520 340 540',sw=0)+fl(420,430,.6,cor=P)+tl(210,490,'três casas',42,f='YS')+tl(752,490,'para o mesmo texto',36,f='YS')
    return s
def w_varal():
    s=pa('M40 60V620M920 60V620',sw=20)+pa('M40 100Q480 210 920 100',sw=7)
    for x,y,r,c in((120,118,-3,P),(330,152,2,LL),(560,154,-2,P),(740,122,4,LL)):s+=g(x,y,.8,folha(180,230,''.join(lin(24,62+i*32,[126,132,110,132,70][i]) for i in range(5))),r)+rc(x+62,y-18,20,44,O,4,5)
    return s+pes(260,480,.9)+pes(480,480,.9,MC,O)+pes(700,480,.9,'#5E3B28',V)+ba(560,350,300,72,AM)+tx(710,398,'Gostei deste aqui!',31)
def w_potes():
    s=rc(60,470,840,26,MD,6)
    for x,t,b,c,q in((90,'“Doces”','“Ventos”',RO,0),(530,'feijão','ausência às sextas',V,1)):s+=rc(x,170,340,300,c,30,7)+rc(x+30,120,280,56,O,10,7)+rc(x+36,250,268,120,P,8,6)+tx(x+170,300,t,42,f='YS')+tx(x+170,346,b,27,w=500)+(ok if q else xis)(x+170,60,40)
    return s+tl(480,560,'título funcional é etiqueta de pote:|diz o que tem dentro',38,f='YS',dy=50)
def w_biblio():
    s=''
    for j in range(2):
        s+=rc(30,190+j*180,430,16,MD,4,5);x=50
        for i in range(8):h=100+int(rnd_(i,j)*50);w=40+i%3*8;s+=rc(x,190+j*180-h,w,h,[O,L,P,V,AM,IN,RO,LL][(i+j*3)%8],4,5);x+=w+4
    s+=pes(560,190,1.15,MC,R)+rc(470,360,200,130,MD,8,7)+ba(610,20,310,120,AM,lado=1)+tl(765,72,'Comece pela|terceira estante.',33,dy=42)
    return s+pes(850,350,1.05,r=O)+g(690,360,.62,I['lupa']())+tl(480,570,'ouça a dica, e procure também|na estante ao lado',38,f='YS',dy=50)
def rnd_(a,b):s=math.sin(a*127.1+b*311.7+.7)*43758.5453;return s-math.floor(s)
def w_presente():
    s=''
    for x,t,c,q in((90,'“Novos olhares”',RO,0),(540,'“Merenda e evasão”',V,1)):
        s+=rc(x,250,330,220,c,8,7)+rc(x-16,200,362,64,O,8,7)+pa(f'M{x+165} 200V470',sw=22)+pa(f'M{x+165} 200C{x+100} 110 {x+30} 150 {x+90} 194ZM{x+165} 200C{x+230} 110 {x+300} 150 {x+240} 194Z',O,7)
        s+=rc(x+10,330,310,76,P,8,6)+tx(x+165,380,t,29,f='YS')+(ok if q else xis)(x+165,60,40)
    return s+tl(255,540,'pode ser|qualquer coisa',36,f='YS',dy=48)+tl(705,540,'é isso mesmo|que tem dentro',36,f='YS',dy=48)
def w_tatica():
    s=rc(60,20,840,500,'#3E7D63',18,8)+pa('M480 20V520M60 160H190V380H60M900 160H770V380H900',sw=6,st=P)+f'<circle cx="480" cy="270" r="80" fill="none" stroke="{P}" stroke-width="6"/>'
    for x,y,t in((190,270,'ler'),(350,130,'coletar'),(350,410,'transcrever'),(620,270,'analisar')):s+=ci(x,y,34,O)+rc(x-90,y+42,180,46,P,10,5)+tx(x,y+75,t,30)
    s+=pa('M230 250L306 156M230 296L306 384M392 140Q520 150 594 240M392 404Q520 400 594 304',sw=8,st=AM,e='stroke-dasharray="4 18"')+pa('M660 270H800M776 246L802 270L776 294',sw=9,st=P)
    return s+tx(480,594,'todo mundo conhece a jogada',42,f='YS')
def w_torneira():
    s=pa('M60 120H380Q470 120 470 200V230',sw=64)+pa('M60 120H380Q470 120 470 200V230',sw=48,st=L)+rc(436,226,70,30,L,4,6)+pa('M260 90V40M200 40H320',sw=20)
    for x,y,t,r in((400,320,'talvez',-8),(560,340,'e se',10),(450,390,'não sei',4),(380,440,'ônibus!',-5)):s+=g(x,y,1,rc(-70,-30,140,52,[AM,V,RO,P][len(t)%4],10,5)+tx(0,7,t,30),r)
    s+=pa('M270 470H690L650 630H310Z',O,8)+tx(480,574,'rascunho',48,f='YS')
    return s+tl(790,200,'deixe correr.|O filtro vem|depois.',38,f='YS',dy=52)
def w_portas():
    s=pa('M40 560H920',sw=9)
    for x,o in((130,0),(560,1)):
        s+=rc(x,60,270,500,T if o else MC,4,9)
        s+=pa(f'M{x} 60L{x-90} 110V610L{x} 560Z',MC,7)+ci(x-66,350,9,P,4) if o else rc(x+34,100,202,170,AM,4,5)+rc(x+34,310,202,200,AM,4,5)+ci(x+236,320,11,P,5)
    s+=tx(265,268,'“',190,O,f='YS')+tx(265,500,'”',190,O,f='YS')+tx(695,330,'“',240,O,f='YS')+tl(695,420,'e o frio|entra',38,P,f='YS',dy=48)
    return s+tx(265,626,'abriu, fechou',36,f='YS')+tx(695,626,'de quem é a frase?',36,f='YS')
def w_onda():
    s=rc(0,0,960,400,AM,0,0)+onda(400,IN)+pa('M0 400Q40 380 80 400T160 400T240 400T320 400T400 400T480 400T560 400T640 400T720 400T800 400T880 400T960 400',sw=8,st=P)
    s+=pa('M250 380V260H300V300H340V240H400V300H440V260H490V380Z',MC,7)+pa('M370 240V180L430 200L370 220',O,6)+rc(346,320,50,60,MD,4,5)
    s+=pes(680,210,1.1,MC,V)+g(740,240,1,rc(0,0,110,140,P,6,6)+lin(18,34,74)+lin(18,62,74)+lin(18,90,46),8)
    return s+ba(560,30,330,110,P,lado=1)+tx(725,98,'Anoto antes da onda.',32)+tl(480,520,'a lembrança é castelo de areia',42,P,f='YS')
def w_labirinto():
    s=rc(40,40,400,400,P,6,8)+pa('M40 120H360V360H120V200H280V280H200M440 200V40M120 440V400',sw=8)+pa('M60 80H400V400H80V160H320V320H160V240H240',sw=8,st=O,e='stroke-dasharray="4 16"')
    s+=rc(520,40,400,400,P,6,8)+seta(550,240,880,240,O,18)+ci(560,240,16,O)
    return s+tl(240,500,'“No que tange à questão|da ausência...”',32,dy=44)+tl(720,500,'“Os estudantes|faltaram.”',32,dy=44)+tx(480,614,'os dois chegam ao mesmo lugar',38,f='YS')
def w_mesap():
    s=g(0,0,1,rc(40,200,380,34,MC,8,7)+pa('M100 234V470',sw=22)+pa('M60 200L100 120H200L230 200',sw=0)+fl(230,40,.7,r=14),10)+tx(180,560,'uma citação só',38,f='YS')
    s+=rc(540,230,380,34,MC,8,7)+''.join(pa(f'M{x} 264V480',sw=22) for x in(580,690,770,880))+fl(660,60,.72)+tx(730,560,'várias que sustentam',38,f='YS')
    for x,t in((580,'Lima'),(690,'Silva'),(770,'Rosa'),(880,'Souza')):y=350+(60 if x in(690,880) else 0);s+=rc(x-48,y,96,46,[AM,V,RO,L][x%4],8,5)+tx(x,y+32,t,28)
    return s+pa('M20 484H940',sw=8)
def w_carteiro():
    s=''
    for x,t,c in((60,'De: Marx',P),(530,'De: Silva',V)):s+=rc(x,60,370,230,c,10,7)+tx(x+30,120,t,34,a='start',f='YS')+rc(x+280,84,64,76,O,4,5)+lin(x+30,170,200)+lin(x+30,204,240)+lin(x+30,238,140)
    s+=pes(480,390,1.15,MC,IN)+pa('M420 344H540L526 316H434Z',R,6)+pa('M410 420L230 310M550 420L700 310',sw=6,st=T,e='stroke-dasharray="4 16"')
    return s+tl(480,620,'quem mandou esta ideia?',40,f='YS')+tl(150,430,'carta|direta',36,f='YS',dy=46)+tl(820,430,'recado|de recado',36,f='YS',dy=46)
def w_corda():
    s=pa('M40 480H920',sw=8)+pes(150,250,1.35,r=O)+pes(810,250,1.35,MC,V)+pa('M230 350H730',sw=22)+pa('M230 350H730',sw=10,st=MC,e='stroke-dasharray="20 10"')+pa('M480 310V400L520 356Z',O,6)
    s+=ba(40,30,330,140,AM)+tl(205,86,'“Cultura” é teatro,|livro, museu.',33,dy=42)+ba(590,30,330,140,L,lado=-1)+tl(755,86,'“Cultura” é o jeito|de viver.',33,dy=42)
    return s+tl(480,550,'os dois têm razão|e ninguém se entende',40,f='YS',dy=52)
def w_russa():
    s=pa('M20 500C120 500 120 120 240 120S340 440 440 440S540 112 660 112S780 400 940 400',sw=34)+pa('M20 500C120 500 120 120 240 120S340 440 440 440S540 112 660 112S780 400 940 400',sw=18,st=O)
    for x,y in((140,300),(240,130),(340,300),(440,450),(550,280),(660,122),(780,280)):s+=pa(f'M{x} {y}V560',sw=6)
    s+=g(636,58,1,rc(-70,-30,130,60,IN,14,6)+pes(-34,-56,.42)+pes(22,-56,.42,MC,V),-6)+pa('M0 560H960',sw=8)
    for x,y,t in((240,90,'pergunta'),(830,340,'resposta')):s+=rc(x-86,y-54,172,52,P,10,5)+tx(x,y-18,t,31)
    return s+tx(480,624,'suba, segure e solte',42,f='YS')
def w_jardins():
    s=rc(300,170,360,300,AM,6,8)+pa('M270 170L480 40L690 170Z',O,8)+tx(480,300,'evasão',52,f='YS')+tx(480,356,'a casa',34,w=500)
    for x,y,t,c in((130,110,'História',L),(830,110,'Economia',V),(130,450,'Psicologia',RO),(830,450,'Pedagogia',P)):
        s+=rc(x-110,y-40,220,80,c,16,6)+tx(x,y+12,t,38,f='YS');X=300 if x<480 else 660;Y=250 if y<300 else 400;s+=pa(f'M{x+(112 if x<480 else -112)} {y}Q{(x+X)/2} {y} {X} {Y}',sw=8,st=O,e='stroke-dasharray="4 18"')+rc(X-(6 if x>480 else 24),Y-46,30,92,MD,3,5)
    return s+tx(480,590,'cada área entra por uma porta',42,f='YS')
def w_neve():
    s=pa('M0 160L960 520V640H0Z',P,8)
    for x,y,r,t in((130,150,34,'seg.'),(330,190,62,'qua.'),(610,240,108,'sex.')):s+=ci(x,y,r,LL,7)+pa(f'M{x-r*.5} {y-r*.2}Q{x} {y-r*.7} {x+r*.5} {y-r*.3}',sw=5,st=L)+tx(x,y+12,t,24+r*.2,f='YS')
    s+=pes(870,370,.85,MC,O)+ba(690,20,250,90,AM,lado=1)+tx(815,78,'Ih...',42,f='YS')
    return s+tl(250,500,'dez minutos hoje|evitam a avalanche',40,f='YS',dy=52)
def w_dial():
    s='';cx,cy=480,330
    for a0,a1,c in((180,230,LL),(230,310,V),(310,360,RO)):
        A,B=math.radians(a0),math.radians(a1);s+=pa(f'M{cx+280*math.cos(A):.0f} {cy+280*math.sin(A):.0f}A280 280 0 0 1 {cx+280*math.cos(B):.0f} {cy+280*math.sin(B):.0f}L{cx+180*math.cos(B):.0f} {cy+180*math.sin(B):.0f}A180 180 0 0 0 {cx+180*math.cos(A):.0f} {cy+180*math.sin(A):.0f}Z',c,7)
    s+=pa('M480 330L500 90',sw=16,st=O)+ci(480,330,34,T,0)+tx(120,400,'sussurro',38,f='YS')+tx(480,24,'última fileira ouve',38,f='YS')+tx(840,400,'grito',38,f='YS')
    return s+g(190,430,.85,I['volume']())+tx(700,520,'“Está me ouvindo?”',36)+tx(700,566,'é uma boa primeira frase',32,w=500)
def w_slides():
    s=''
    for x,q in((30,0),(500,1)):s+=rc(x,100,430,280,P,10,8)+pa(f'M{x+215} 380V440M{x+150} 440H{x+280}',sw=10)+(ok if q else xis)(x+215,48,38)
    s+=tx(60,146,'Considerações acerca da questão',22,a='start')+''.join(lin(60,166+i*18,[370,360,372,350,366,372,340,368,372,360,300][i],s=6,o=.6) for i in range(11))
    s+=tl(715,170,'Sexta é o dia|mais vazio',40,f='YS',dy=48)+''.join(rc(590+i*54,356-h,38,h,O if i==4 else L,3,5) for i,h in enumerate([60,54,64,58,120]))
    return s+tx(245,510,'o público lê',38,f='YS')+tx(245,556,'e para de ouvir',34,w=500)+tx(715,510,'o público olha',38,f='YS')+tx(715,556,'e escuta você',34,w=500)
def w_sol():
    s=ci(260,220,120,AM,7)+''.join(pa(f'M{260+150*math.cos(a):.0f} {220+150*math.sin(a):.0f}L{260+190*math.cos(a):.0f} {220+190*math.sin(a):.0f}',sw=14,st=O) for a in[i*math.pi/6 for i in range(12)])
    s+=pa('M340 290L450 350',sw=6)+pa('M440 330L480 300H760V400H480Z',P,6)+tx(620,362,'(Silva, 2020)',36)+pa('M450 280L780 420',sw=12,st=O)
    return s+tl(700,90,'“O sol nasce|todos os dias”',42,f='YS',dy=54)+tx(700,212,'não precisa de fonte',34,w=500)+tl(480,520,'“Faltam mais às sextas”|precisa',42,f='YS',dy=54)
def w_geladeira():
    s=rc(70,20,380,590,LL,30,8)+pa('M70 210H450',sw=7)+pa('M400 100V170M400 260V400',sw=14)
    s+=g(120,250,1,rc(0,0,220,190,P,3,5)+pa('M30 160V100L70 64L110 100V160Z',sw=7,st=O)+pa('M150 160V110M150 110q-30 -10 -10 -34q20 -24 34 6q20 24 -24 28',sw=7,st='#3E7D63')+ci(186,34,16,AM,5)+rc(96,-14,28,28,O,14,5),-5)+g(140,60,1,rc(0,0,200,110,P,3,5)+tx(100,48,'meu 1º artigo',29,f='YS')+tx(100,84,'2019',26,w=500)+rc(86,-14,28,28,V,14,5),4)
    s+=seta(490,320,590,320,O,12)+fl(640,130,1.35)+rc(664,420,210,56,V,12,5)+tx(769,458,'o de hoje',34)
    return s+tl(770,540,'um precisou|do outro',38,f='YS',dy=48)
def w_gritar():
    s=ba(40,40,500,300,O)+tl(290,150,'A Escola E A|Educação No|Brasil',58,P,f='YS',dy=66)+pes(130,440,1.1)+ba(620,120,300,180,V,lado=-1)+tl(770,190,'A escola|no Brasil',46,f='YS',dy=56)+pes(840,420,1.1,MC,L)
    return s+tl(480,500,'maiúscula demais|soa como grito',40,f='YS',dy=52)
def w_cadeiras():
    s=ci(330,320,96,MC,7)+tx(330,334,'pauta?',38,f='YS')
    for k in range(6):
        a=k*math.pi/3+.5;x,y=330+225*math.cos(a),320+190*math.sin(a);s+=rc(x-36,y-36,72,72,[L,V,AM,RO,LL,O][k],14,6)+(tx(x,y+14,'?',44,f='YS') if k not in(1,4) else ci(x,y,24,AM if k==1 else MC,5))
    s+=g(650,60,1.15,I['cal']())+ok(900,300,38)
    return s+tl(790,400,'toda primeira|terça, às 10h',38,f='YS',dy=50)+tx(330,610,'cadê todo mundo?',38,f='YS')+tx(790,520,'e a pauta na véspera',32,w=500)
def w_nota():
    s=fl(130,20,2.2)+f'<circle cx="740" cy="120" r="84" fill="{P}" stroke="{O}" stroke-width="12"/>'+tx(740,146,'5,0',72,O,f='YS')+pa('M640 210L840 30',sw=18)
    s+=rc(620,270,300,150,V,14,7)+tl(770,336,'versão 1|de muitas',42,f='YS',dy=52)+pa('M640 440V480M690 440V480M740 440V480',sw=0)
    for i in range(5):s+=ci(650+i*60,480,20,O if i==0 else P,6)+(pa(f'M{672+i*60} 480H{688+i*60}',sw=6) if i<4 else '')
    return s+tx(770,560,'o texto está crescendo',34,w=500)
def w_postal():
    s=g(90,40,1,rc(0,0,780,440,P,10,8)+pa('M470 40V400',sw=5)+rc(640,40,100,120,O,4,6)+pa('M510 220H740M510 270H740M510 320H660',sw=5)+''.join(tx(40,90+i*62,t,34,a='start',w=500) for i,t in enumerate(['Fomos a duas escolas.','Ouvimos 20 estudantes.','Quase todos citam','o horário do ônibus.','Voltamos com ideias.']))+pino_em(690,150).replace('scale(0.85)','scale(.6)'),-2)
    return s+tl(480,560,'resumo é cartão-postal:|a viagem inteira em cinco linhas',40,f='YS',dy=52)
def w_rota():
    s=rc(60,20,840,470,V,20,7)+pa('M100 440L420 300L560 330L860 80',sw=22)+pa('M100 440L420 300L560 330L860 80',sw=10,st=L)+pa('M420 300L380 140L640 100L860 80',sw=26)+pa('M100 440L420 300L380 140L640 100L860 80',sw=14,st=O)
    s+=g(490,300,1,pa('M0 -44L44 34H-44Z',AM,6)+pa('M0 -14V12',sw=8)+ci(0,24,4,T,0))+pino_em(860,86)+ci(100,440,20,P,7)+rc(560,380,310,80,P,14,6)+tx(715,430,'Recalculando a rota...',29)
    return s+tl(480,560,'mudou o caminho?|Anote por quê',42,f='YS',dy=54)
def w_poco():
    s=rc(0,200,960,440,MC,0,0)+pa('M0 200H960',sw=8)+rc(150,200,120,420,T,0,0)+rc(600,200,240,170,T,0,0)+rc(600,300,240,70,L,0,0)+pa('M600 300q30 -14 60 0t60 0t60 0t60 0',sw=6,st=P)
    s+=pes(210,540,.55,r=O)+ba(290,470,200,84,P)+tx(390,524,'Só mais um...',29)+pes(560,60,.9,MC,V)
    return s+tx(210,170,'cavar sem parar',38,f='YS')+tx(760,170,'achou água',38,f='YS')+tl(720,470,'para a sua pergunta,|já basta',38,P,f='YS',dy=50)
def w_antena():
    s=pes(210,250,1.7)+pa('M190 160L150 70M232 160L272 70',sw=9)+ci(150,64,16,O)+ci(272,64,16,O)+''.join(pa(f'M{360+i*46} {190-i*18}Q{392+i*46} 250 {360+i*46} {310+i*18}',sw=10,st=O,e='stroke-dasharray="6 16"') for i in range(3))
    s+=lap(570,170,300,220,tx(720,290,'|',70,f='YS')+pa('M720 236V310',sw=6))
    return s+xis(500,130,38)+tl(720,520,'0 palavras',44,f='YS')+tx(210,570,'mil ideias',44,f='YS')+tx(480,630,'entre uma e outra, as mãos',36,w=500)
def w_ponto():
    s=rc(60,190,500,250,O,34,8)+''.join(rc(90+i*114,220,96,96,P,8,6)+pes(138+i*114,270,.42,[AM,MC,AM,'#5E3B28'][i],[L,V,RO,AM][i]) for i in range(4))+ci(170,446,46,P,12)+ci(450,446,46,P,12)+rc(200,150,220,56,T,8,0)+tx(310,190,'LOTADO',36,AM)
    s+=pa('M760 500V130',sw=14)+rc(690,60,140,90,L,10,7)+tx(760,120,'ponto',38,f='YS')+pes(870,350,1,MC,V)+pa('M20 500H940',sw=8)
    return s+tl(480,570,'não foi com você.|O próximo já vem',40,f='YS',dy=50)
def w_louro():
    s=g(40,110,1.75,I['papagaio']())+ba(490,40,440,250,P)+tl(710,110,'Os jovens dizem que|os jovens faltam. Os|jovens trabalham.',36,dy=52)+ba(490,370,440,150,V)+tl(710,430,'Eles faltam porque|trabalham.',36,dy=50)
    return s+tx(710,342,'jovens, jovens, jovens',30,O,f='YS')+tx(480,626,'o ouvido cansa antes do olho',38,f='YS')
