"""Ilustracoes de outubro a dezembro de 2027."""
from cenas3 import *
PT='#5E3B28'
def lt(x,y,n,p=34,c=T,s=8,w=(200,170,210,150,190,130)):return ''.join(lin(x,y+i*p,w[i%6],c,s) for i in range(n))
@ic('marcador')
def _():return g(130,118,1,rc(-40,-100,80,130,AM,10,8)+pa('M-28 30H28L14 74H-14Z',P,8)+pa('M-14 74H14V96L-14 84Z',O,6),35)
@ic('barco')
def _():return pa('M124 20V160',sw=10)+pa('M136 26L220 146H136Z',P,8)+pa('M112 60L44 146H112Z',O,8)+pa('M20 166H240L204 218H60Z',MC,8)
@ic('bolo')
def _():return pa('M30 110L130 60L236 96V190H30Z',AM,8)+pa('M30 110H236',sw=8)+pa('M30 150H236',sw=12,st=O)+ci(140,40,18,O,6)
@ic('tubo2')
def _():return pa('M100 20V90L40 200Q36 220 60 220H200Q224 220 220 200L160 90V20Z',P,8)+pa('M70 150H190L216 204Q218 214 204 214H56Q42 214 44 204Z',O,0)+pa('M84 20H176',sw=11)+ci(118,176,9,P,4)+ci(150,190,7,P,4)
@ic('anzol')
def _():return pa('M160 10V140A50 50 0 0 1 60 140V120L88 146',sw=15)+ci(160,20,14,O,6)
@ic('tartaruga')
def _():return pa('M50 160Q60 60 130 60T210 160Z',V,8)+pa('M100 70L88 160M160 70L172 160M56 120H204',sw=6)+pa('M210 150Q214 110 240 116Q258 130 236 160Z',AM,7)+pa('M76 162V196M182 162V196',sw=18)+ci(238,130,4,T,0)
@ic('sanduiche')
def _():return pa('M30 90Q40 30 130 30T230 90Z',MC,8)+pa('M20 104Q60 130 90 106T160 106T240 106V126H20Z',V,7)+rc(28,128,204,26,O,6,7)+rc(30,158,200,44,MC,16,8)
@ic('ferro')
def _():return pa('M20 190H230Q226 110 130 110H60Q28 130 20 190Z',L,8)+pa('M70 110V70H190V126',sw=16)+rc(20,190,212,20,P,4,7)
@ic('colar')
def _():return pa('M30 40Q40 190 130 190T230 40',sw=7)+''.join(ci(x,y,17,c,6) for x,y,c in((42,96,O),(76,154,V),(130,188,AM),(184,154,V),(218,96,O)))
@ic('cortina')
def _():return rc(20,20,220,190,LL,4,8)+pa('M20 20H120Q110 130 20 170Z',O,8)+pa('M240 20H140Q150 130 240 170Z',O,8)+pa('M20 210H240',sw=12)
@ic('meias')
def _():return pa('M50 20H110V120L170 160Q186 200 146 206Q110 206 50 160Z',O,8)+pa('M50 56H110',sw=9,st=P)+pa('M150 20H210V110L250 146Q262 186 222 190Q190 186 160 128L150 100Z',L,8)+pa('M154 56H206',sw=9,st=P)
@ic('violao')
def _():return g(130,118,1,rc(-9,-116,18,120,MD,4,6)+pa('M0 -20C40 -20 44 10 34 26C70 50 52 100 0 100C-52 100 -70 50 -34 26C-44 10 -40 -20 0 -20Z',O,8)+ci(0,40,18,T,0)+pa('M-20 74H20',sw=8),30)
@ic('ima')
def _():return pa('M40 30V120A90 90 0 0 0 220 120V30H168V120A38 38 0 0 1 92 120V30Z',O,8)+pa('M40 30H92V68H40ZM168 30H220V68H168Z',P,8)
@ic('cao')
def _():return pa('M60 90Q30 40 70 40L96 60H164L190 40Q230 40 200 90Q210 180 130 190Q50 180 60 90Z',MC,8)+ci(100,110,8,T,0)+ci(160,110,8,T,0)+pa('M116 138H144L130 154Z',T,3)+pa('M130 154Q118 172 104 162M130 154Q142 172 156 162',sw=6)
@ic('caneca')
def _():return rc(50,80,130,130,O,16,8)+pa('M180 106Q236 106 236 146T180 186',sw=14)+pa('M86 60Q76 40 90 20M130 60Q120 40 134 20',sw=8)
@ic('rojao')
def _():return ''.join(pa(f'M{130+40*math.cos(k*.785):.0f} {110+40*math.sin(k*.785):.0f}L{130+92*math.cos(k*.785):.0f} {110+92*math.sin(k*.785):.0f}',sw=13,st=[O,IN][k%2]) for k in range(8))+ci(130,110,18,AM,6)
def x_brilho():
    s=''
    for x,q in((90,0),(540,1)):
        s+=rc(x,60,330,410,P,10,7)
        for i in range(8):
            if not q or i==3:s+=rc(x+28,88+i*46,[270,240,274,250,262,220,270,180][i],34,AM,4,0)
            s+=lin(x+40,105+i*46,[246,216,250,226,238,196,246,156][i])
        s+=(ok if q else xis)(x+330,70,42)
    return s+tx(255,530,'tudo marcado',40,f='YS')+tx(705,530,'uma escolha',40,f='YS')
def x_ele():
    s=''.join(pes(x,270,1.15,p,r)+tx(x,500,t,36,f='YS') for x,p,r,t in((170,AM,IN,'Ana'),(400,MC,O,'Freire'),(630,PT,V,'Beto')))
    return s+pa('M790 160Q640 90 410 190M790 170Q720 170 650 210M790 150Q480 10 190 190',sw=5,e='stroke-dasharray="2 15"')+rc(770,110,160,100,AM,16,7)+tx(850,176,'“ele”',46,f='YS')+tl(480,570,'repetir o nome evita a adivinhação',38,f='YS')
def x_bilhete():
    s=rc(90,60,360,480,LL,20,8)+pa('M90 220H450',sw=8)+pa('M400 110V180M400 260V370',sw=16)
    s+=g(250,370,1,rc(-110,-100,190,190,AM,2,6)+tl(-14,-50,'Eles faltam|porque o ônibus|atrasa.',23,dy=34)+ci(-14,-96,13,O,5),-4)
    for i in range(4):s+=g(740,300,1,rc(-120,-170,240,330,P,6,6),8-i*4)
    s+=lt(646,170,7,40,w=(190,170,186,160,190,150))+xis(870,130,44)+ok(450,70,44)
    return s+tx(270,600,'um bilhete',40,f='YS')+tx(740,560,'um tratado',40,f='YS')
def x_navega():
    s=rc(0,30,960,560,LL,0,0)+onda(400,L)+g(250,120,1.5,I['barco']())
    s+=pes(480,300,.75,MC,V)+g(700,150,1,pa('M-110 -70L-40 -100L40 -70L110 -100V80L40 110L-40 80L-110 110Z',P,7)+pa('M-40 -100V80M40 -70V110',sw=5)+pa('M-80 60Q-40 -20 0 20T80 -50',sw=6,st=O,e='stroke-dasharray="4 14"')+xis(80,-50,16,O))
    return s+pa('M560 250Q600 210 600 200',sw=5)+tl(480,540,'o vento muda.|O projeto mostra por onde voltar',38,f='YS',dy=50)
def x_conte():
    s=rc(90,150,420,290,P,10,8)+pa('M90 150L300 320L510 150',sw=8)+rc(380,340,100,70,O,4,5)
    s+=ba(560,60,340,170,V)+tl(730,124,'Uma parte já saiu|nos anais do evento.',33,dy=44)
    return s+tx(300,510,'carta ao editor',42,f='YS')+pes(800,360,1.15,MC,O)+tl(730,590,'dito antes, vira cuidado',34,f='YS')+tx(300,570,'junto com o artigo',32)
def x_obrigado():
    s=fl(90,50,2.1)+rc(120,370,330,120,AM,8,6)+tx(285,420,'Agradecimentos',36,f='YS')+tx(285,462,'à agência, ao grupo...',28,w=500)
    s+=g(470,352,.72,I['lupa']())
    for y,t,c in((60,'quem financia',V),(170,'quem ajudou',RO),(280,'onde foi feito',L)):s+=rc(600,y,310,80,c,12,6)+tx(755,y+52,t,36,f='YS')
    return s+tx(480,600,'as últimas linhas também informam',38,f='YS')
def x_degrau():
    s=''
    for i,(t,c) in enumerate((('resenha',O),('comunicação',AM),('artigo',V))):s+=rc(90+i*260,430-i*110,260,120+i*110,c,0,8)+tx(220+i*260,500-i*110,t,36,f='YS')
    return s+pes(220,230,1.2,MC,IN)+pa('M620 120V210M620 124H700L680 150L700 176H620',O,7)+tx(480,610,'comece pelo degrau baixo',40,f='YS')
def x_metade():
    s=rc(0,300,150,290,MC,0,7)+rc(810,300,150,290,MC,0,7)+rc(150,440,660,150,L,0,0)+pa('M150 470Q230 450 310 470T470 470T630 470T810 470',sw=6,st=P)
    s+=pa('M60 300H520L560 270L550 330L510 340H60Z',P,8)+''.join(pa(f'M{x} 304V336',sw=6) for x in range(120,520,70))+pes(400,140,1.1,AM,O)
    s+=pa('M580 300H880',sw=8,e='stroke-dasharray="4 22"')+tx(730,250,'conclusão',42,f='YS')
    return s+tx(760,190,'?',90,O,f='YS')+tx(480,550,'o leitor ficou no meio',40,f='YS')
def x_placanao():
    s=''
    for i,d in enumerate(('seg','ter','qua','qui','sex')):
        x=60+i*170;s+=rc(x,90,156,330,P,12,6)+rc(x,90,156,64,[L,RO,L,RO,L][i],12,6)+tx(x+78,134,d,38,f='YS')
    for x,y,t,c in((60,170,'aula',V),(230,170,'escrita',AM),(400,170,'aula',V),(570,170,'escrita',AM),(740,170,'aula',V),(60,290,'leitura',LL),(400,290,'grupo',LL),(740,290,'folga',O)):s+=rc(x+12,y,132,104,c,8,5)+tx(x+78,y+64,t,33,f='YS')
    return s+ba(220,460,520,90,O,lado=-1)+tx(480,520,'Este mês eu não consigo.',36)
def x_tabela():
    s=rc(60,80,380,330,P,8,7)+rc(60,80,380,66,L,8,7)+pa('M60 230H440M60 320H440M250 80V410',sw=6)
    for y,a,b in((126,'dia','faltas'),(200,'terça','4'),(290,'quinta','6'),(380,'sexta','19')):s+=tx(155,y,a,34,f='YS')+tx(345,y,b,38 if b!='19' else 54,O if b=='19' else T,f='YS')
    s+=rc(520,80,380,140,RO,10,6)+tl(710,130,'“Terça 4, quinta 6,|sexta 19...”',32,dy=44)+xis(895,84,38)
    s+=rc(520,270,380,140,V,10,6)+tl(710,320,'“Na sexta, a falta|triplica.”',32,dy=44)+ok(895,274,38)
    return s+tl(480,500,'a tabela mostra tudo:|o texto aponta o que importa',40,f='YS',dy=54)
def x_bolo():
    s=pa('M70 500H550',sw=10)+rc(110,280,400,210,AM,14,8)+rc(110,350,400,34,O,0,6)+pa('M110 300Q110 250 170 250H450Q510 250 510 300Q490 340 470 300Q440 350 410 300Q380 340 350 300Q310 350 280 300Q250 340 220 300Q180 350 150 300Q130 330 110 300Z',P,7)
    s+=tx(310,450,'capítulo 2',42,f='YS')+pa('M310 250V200',sw=9)+ci(310,182,18,O)
    s+=seta(560,330,650,330,O,11)+pa('M690 390H900',sw=9)+rc(740,250,110,130,AM,8,7)+rc(740,300,110,26,O,0,5)+tl(795,450,'uma página|hoje',36,f='YS',dy=44)
    return s+tx(480,600,'ninguém come o bolo inteiro de uma vez',38,f='YS')
def x_lab():
    s=pa('M60 500H900',sw=10)+rc(60,500,840,30,MD,0,6)
    s+=g(330,190,1.35,I['tubo2']())+fl(440,60,.75,r=8)+pa('M500 230V260',sw=5)
    s+=pes(190,350,1.15,MC,P)+pa('M150 346H182M198 346H230M182 346H198',sw=6)+ci(166,346,20,'none',6)+ci(214,346,20,'none',6)
    s+=ba(640,110,270,150,AM)+tl(775,168,'Aqui eu|me perdi!',38,f='YS',dy=46)+rc(700,370,150,120,V,6,6)+tl(775,424,'página 4:|refazer',28,dy=38)
    return s+tx(480,600,'texto também passa por teste',40,f='YS')
def x_usado():
    s=pa('M480 180Q330 110 120 150V500Q330 460 480 530Q630 460 840 500V150Q630 110 480 180Z',P,8)+pa('M480 180V530',sw=7)
    s+=''.join(lin(170,230+i*48,[250,220,250,200,240][i]) for i in range(5))+''.join(lin(540,230+i*48,[240,250,200,250,180][i]) for i in range(5))
    s+=rc(536,308,220,30,AM,3,0)+lin(540,326,200)
    for x,y,c in((820,190,O),(820,270,V),(820,350,L)):s+=rc(x,y,80,46,c,3,5)
    s+=tx(290,476,'e hoje?',46,O,f='YS',e='transform="rotate(-6 290 476)"')+pa('M150 200Q136 260 150 320',sw=7,st=O)+ci(720,440,38,'none',9).replace(T,MC)
    return s+tx(480,610,'marca de lápis é sinal de conversa',38,f='YS')
def x_anzol():
    s=onda(330,L)+pes(170,130,1,MC,V)+pa('M210 220L470 60',sw=12,st=MD)+pa('M470 60V330',sw=5)+g(405,320,.85,I['anzol']())
    s+=rc(300,480,370,90,O,16,7)+tl(485,518,'“Você também acha|a escola ruim?”',30,dy=36)
    s+=g(760,430,1,pa('M-80 0Q0 -70 90 0Q0 70 -80 0Z',AM,7)+pa('M80 0L130 -40V40Z',AM,7)+ci(-40,-8,9,T,0)+pa('M-66 14q14 10 26 2',sw=5))
    return s+ba(660,130,260,100,P)+tx(790,194,'Acho... né?',36,f='YS')
def x_tarta():
    s=pa('M40 480H920',sw=9)+''.join(pa(f'M{x} 480V452',sw=7)+tx(x,530,t,32,f='YS') for x,t in((130,'1ª página'),(400,'10ª'),(640,'20ª')))
    s+=g(330,180,1.35,I['tartaruga']())+g(480,130,1,rc(-50,-10,110,150,P,6,6)+lt(-32,24,4,30,w=(70,60,74,40)),-8)
    s+=pa('M840 480V150',sw=10)+pa('M840 156H930L910 190L930 224H840Z',O,7)
    return s+tx(480,600,'uma página por dia chega lá',42,f='YS')
def x_filme():
    s=rc(40,130,880,320,T,10,0)
    for i in range(14):s+=rc(62+i*62,146,34,26,P,4,0)+rc(62+i*62,408,34,26,P,4,0)
    for i,(t,c) in enumerate((('escolhi',AM),('testei',V),('ouvi',L),('comparei',RO))):
        x=62+i*212;s+=rc(x,190,200,200,c,4,0)+tx(x+100,360,t,38,f='YS')+tx(x+100,280,str(i+1),86,f='YS')
    return s+tl(480,530,'quem lê precisa ver|a cena 1 antes da cena 2',40,f='YS',dy=52)
def x_planeta():
    s=rc(30,30,900,480,T,24,0)+''.join(f'<circle cx="{60+(i*137)%840}" cy="{60+(i*89)%420}" r="3" fill="{P}"/>' for i in range(30))
    s+=ci(220,380,80,L)+pes(220,190,.75,AM,O)+pa('M120 470V480',sw=0)
    s+=ci(650,420,130,V)+pa('M560 400Q650 370 740 410',sw=6)+pes(560,190,.8,MC,IN)+pes(660,160,.8,PT,O)+pes(760,190,.8,AM,RO)
    s+=rc(30,510,900,130,LL,0,0)
    return s+tx(220,570,'sem leitores',38,f='YS')+tx(660,570,'com quem discordar',38,f='YS')
def x_sandu():
    s=pa('M190 180Q200 60 460 60T730 180Z',MC,8)+''.join(pa(f'M{x} {y}l14 -8',sw=6,st=P) for x,y in((330,120),(430,95),(540,105),(620,140)))
    s+=pa('M160 200Q220 250 280 205T420 205T560 205T760 205V240H160Z',V,7)+rc(180,244,560,120,O,14,8)+rc(180,372,560,40,AM,4,7)+rc(190,420,540,90,MC,30,8)
    s+=tx(460,320,'capítulo 2: já sei contar',42,f='YS')+tx(460,156,'introdução',36,f='YS')+tx(460,478,'conclusão',36,f='YS')
    return s+seta(900,304,770,304,O,13)+tx(480,590,'comece pelo recheio',44,f='YS')
def x_paredao():
    s=''
    for x,t in((60,'muralha'),(520,'com respiro')):
        s+=rc(x,60,380,420,P,8,7)+tx(x+190,550,t,42,f='YS')
    s+=''.join(lin(88,96+i*27,324,s=9) for i in range(14))
    for y,n in((96,3),(220,4),(372,3)):s+=''.join(lin(548+(40 if i==0 else 0),y+i*27,(284 if i==0 else 200 if i==n-1 else 324),s=9) for i in range(n))
    s+=g(486,196,1,'')+pes(480,250,0,AM)
    return s+xis(440,70,38)+ok(900,70,38)
def x_teatro():
    s=rc(90,50,780,440,LL,8,8)+pa('M90 490H870',sw=14)
    s+=pes(480,240,1.25,MC,O)+ba(550,90,190,90,P,lado=1)+tx(645,146,'Por quê?',36,f='YS')
    s+=pa('M90 50H330Q320 330 90 400Z',O,8)+pa('M870 50H730Q740 330 870 400Z',O,8)+pa('M160 60Q160 260 100 340M240 60Q230 260 110 380M800 60Q800 260 862 340',sw=6)
    for x in(200,340,480,620,760):s+=ci(x,560,34,T,0)
    return s+tx(480,628,'pergunta, busca, surpresa e resposta',36,f='YS')
def x_karaoke():
    s=rc(300,50,560,330,T,18,0)+rc(324,74,512,282,IN,8,0)+tl(580,150,'os resultados indicam|que a maioria dos|participantes relatou...',38,P,f='YS',dy=62)+''.join(tx(x,y,'♪',60,AM) for x,y in((380,336),(780,336)))
    s+=pes(160,300,1.35,AM,O)+g(232,330,1,rc(-9,0,18,70,T,4,0)+ci(0,-6,22,L),24)
    s+=pa('M540 380V440H640V380',P,7)
    return s+tl(560,520,'se está tudo na tela,|quem precisa de você?',40,f='YS',dy=52)
def x_ferro():
    s=pa('M60 460H900',sw=12)+rc(90,300,300,150,P,6,7)+pa('M120 340q20 -20 40 0t40 0t40 0t40 0t40 0M120 380q20 -20 40 0t40 0t40 0t40 0M120 420q20 -20 40 0t40 0t40 0',sw=8)
    s+=g(390,160,1.35,I['ferro']())+rc(720,300,170,150,P,6,7)+lt(744,340,3,40,w=(120,120,80))
    s+=pa('M420 130Q400 100 420 70M500 110Q480 80 500 50M580 120Q560 90 580 60',sw=8,st=IN)+pa('M260 460L200 600M700 460L760 600',sw=12,st=MD)
    return s+tx(480,560,'de ponta a ponta',44,f='YS')
def x_contas():
    s=''.join(ci(x,y,34,c)+tx(x,y+11,t,28,f='YS') for x,y,c,t in((110,190,O,'A'),(230,130,V,'B'),(330,240,AM,'C'),(170,320,L,'D'),(300,380,RO,'E')))
    s+=pa('M540 100Q550 400 720 400T900 100',sw=7)+''.join(ci(x,y,38,c)+tx(x,y+11,t,28,f='YS') for x,y,c,t in((552,190,O,'A'),(596,310,AM,'C'),(720,398,V,'B'),(844,310,RO,'E'),(888,190,L,'D')))
    s+=seta(400,250,490,250,O,11)
    return s+tl(220,490,'contas soltas:|um resumo por autor',36,f='YS',dy=48)+tl(720,490,'colar:|a sua ideia é o fio',36,f='YS',dy=48)
def x_edai():
    s=pes(200,260,1.5,MC,V)+ba(270,40,260,130,O,lado=1)+tx(400,124,'E daí?',58,f='YS')
    s+=rc(580,70,320,420,P,10,7)+tx(740,130,'Justificativa',42,f='YS')
    for i,(t,c) in enumerate((('quem ganha',V),('o que falta saber',AM),('por que agora',L))):s+=rc(606,164+i*104,268,80,c,10,5)+tx(740,214+i*104,t,30,f='YS')
    return s+tx(480,580,'responda antes que perguntem',42,f='YS')
def x_chegada():
    s=pa('M0 520H960',sw=9)+rc(420,150,480,370,AM,0,8)+pa('M390 150L660 30L930 150Z',O,8)+rc(560,300,170,220,MD,0,7)+pa('M560 300L640 330V545L560 520Z',MC,7)
    s+=rc(450,220,80,90,LL,0,6)+rc(790,220,80,90,LL,0,6)+tx(660,220,'ESCOLA',42,f='YS')
    s+=pes(660,390,.0)+pes(210,370,1.1,AM,V)+ba(60,170,290,110,P)+tl(205,216,'Oi! Posso ajudar|com as cadeiras?',29,dy=36)
    return s+tx(480,600,'chegue como visita, e não como fiscal',38,f='YS')
def x_revistas():
    s=rc(60,60,840,430,MD,10,8)
    for i in range(4):
        x=92+i*200;c=[O,V,L,RO][i];s+=rc(x,96,176,250,c,6,6)+rc(x+16,116,144,40,P,3,4)+tx(x+88,146,['2026.1','2026.2','2027.1','2027.2'][i],27,w=600)+lt(x+24,196,4,34,w=(120,100,126,80))
    s+=rc(76,350,808,30,MC,4,6)+tx(480,440,'últimas edições',46,P,f='YS')
    return s+tl(480,550,'folheie duas antes de enviar o seu texto',38,f='YS')
def x_retrato():
    s=rc(90,70,360,400,P,8,7)+rc(120,100,300,250,LL,4,6)+g(270,225,1,pa('M0 -60Q-60 -90 -120 -70V70Q-60 50 0 80Q60 50 120 70V-70Q60 -90 0 -60Z',AM,7)+pa('M0 -60V80',sw=6))+tx(270,420,'o autor diz que...',34,f='YS')+ok(450,70,42)
    s+=g(700,200,1,g(0,0,1,rc(-90,-46,180,92,MD,10,8)+rc(-108,-52,30,104,O,6,7)+rc(78,-52,30,104,O,6,7),-28)+pa('M20 50L70 190',sw=20,st=T)+pa('M20 50L70 190',sw=10,st=MC))
    s+=rc(610,400,200,40,MD,8,7)+xis(870,90,42)
    return s+tx(270,560,'registrar',44,f='YS')+tx(710,560,'julgar',44,f='YS')
def x_meias():
    s=pa('M40 120Q480 180 920 120',sw=8)
    m=lambda x,c,k:g(x,140,1.1,rc(0,0,80,24,c,3,6)+pa('M0 20H80V140L140 180Q156 224 112 230Q70 230 0 184Z',c,7)+k)
    l=''.join(pa(f'M4 {y}H76',sw=9,st=P) for y in(50,80,110));b=''.join(ci(x,y,8,P,0) for x,y in((24,56),(56,84),(26,112),(60,150)))
    s+=m(90,O,l)+m(260,IN,b)+m(560,AM,l)+m(730,AM,l)
    return s+xis(260,460,40)+ok(730,460,40)+tl(260,550,'(SILVA, 2020)|(Souza, 2021)',32,dy=42)+tl(730,550,'(Silva, 2020)|(Souza, 2021)',32,dy=42)
def x_endereco():
    s=rc(90,90,560,330,P,10,8)+rc(560,112,68,82,L,3,6)+tl(130,190,'ECO, Umberto.|Como se faz uma tese.|São Paulo:',34,a='start',f='YS',dy=60)
    s+=rc(330,276,200,54,'none',6,5).replace('/>',' stroke-dasharray="10 10"/>')+tx(430,314,'editora?',32,O,w=600)
    s+=pes(800,250,1.3,MC,IN)+rc(738,170,124,30,IN,6,6)+ba(690,40,240,90,AM)+tx(810,98,'Onde entrego?',30)
    return s+tl(480,510,'com o endereço inteiro,|qualquer pessoa encontra o livro',38,f='YS',dy=50)
def x_violao():
    s=pes(310,170,1.4,AM,V)+g(330,330,1.5,g(0,0,1,rc(-9,-150,18,130,MD,4,6)+pa('M0 -40C40 -40 44 -8 34 8C70 32 52 84 0 84C-52 84 -70 32 -34 8C-44 -8 -40 -40 0 -40Z',O,7)+ci(0,20,17,T,0)+pa('M-20 56H20',sw=8),62))
    for i,(d,h) in enumerate((('dia 1',60),('dia 10',130),('dia 30',230))):s+=rc(610+i*105,420-h,84,h,[RO,AM,V][i],6,6)+tx(652+i*105,462,d,28,w=600)
    return s+tx(760,150,'gosto',44,f='YS')+tl(480,580,'o gosto vem com a mão treinada',40,f='YS')
def x_baloes():
    b=lambda x,y,s,c,d:g(x,y,s,pa('M0 120C-90 70 -100 -90 0 -90C100 -90 90 70 0 120Z',c,7)+pa('M0 120C-30 60 -34 -60 0 -90C34 -60 30 60 0 120Z',d,6)+pa('M-24 110L-20 150M24 110L20 150',sw=5)+rc(-28,150,56,40,MD,6,6))
    s=rc(0,30,960,470,LL,0,0)+pa('M0 500V430L200 330L420 450L640 360L960 460V500Z',V,0)
    s+=b(190,180,1.1,O,AM)+b(480,130,.8,L,P)+b(760,230,1.2,RO,P)
    s+=pa('M60 90q20 -24 44 0q34 -10 36 20H40q0 -20 20 -20ZM600 110q20 -24 44 0q34 -10 36 20H580q0 -20 20 -20Z',P,5)
    return s+tl(480,560,'cada um sobe no seu tempo',42,f='YS')
def x_chuva():
    s=pa('M480 60V500',sw=5,e='stroke-dasharray="4 16"')
    s+=pes(230,330,1.3,MC,IN)+g(110,70,.95,pa('M66 180C6 178 8 106 62 104C68 34 164 24 184 88C242 74 268 154 212 180Z',L,8))+''.join(pa(f'M{x} 260l-10 26',sw=8,st=IN) for x in(160,220,290))
    s+=ci(850,110,46,AM)+pes(690,330,1.3,AM,O)+ba(560,140,240,110,P)+tl(680,186,'Este artigo|mostra que...',31,dy=38)
    return s+tl(230,570,'“Peço desculpas por...”',36,f='YS')+tx(700,570,'direto ao assunto',38,f='YS')
def x_ima():
    s=g(80,130,1.7,g(130,118,1,g(-130,-118,1,I['ima']()),90))
    for x,y,t in((560,110,'meus alunos faltam'),(620,250,'eu trabalho à noite'),(560,390,'moro longe')):s+=rc(x,y,340,84,[V,AM,RO][(y-110)//140],14,6)+tx(x+170,y+54,t,30,f='YS')+pa(f'M{x-90} {y+42}H{x-24}',sw=7,st=IN)
    return s+tx(230,340,'',30)+tl(480,570,'o leitor vem quando se reconhece',40,f='YS')
def x_margem():
    s=rc(230,40,460,500,P,8,8)+''.join(lin(330,96+i*44,[300,320,280,320,300,320,260,320,300,220][i]) for i in range(10))+rc(326,168,330,30,AM,3,0)+lin(330,184,320)
    s+=pa('M310 160Q290 184 310 210M720 330Q640 340 650 316',sw=6,st=O)
    for x,y,t,c in((60,130,'e no Norte?',V),(40,340,'ver Souza',L),(700,240,'discordo!',RO),(700,400,'usar no cap. 2',AM)):s+=rc(x,y,230,76,c,10,6)+tx(x+115,y+48,t,31,f='YS')
    return s+tx(460,600,'a margem é sua',44,f='YS')
def x_esteira():
    s=rc(0,400,960,60,T,0,0)+''.join(ci(50+i*96,430,20,LL,0) for i in range(10))+rc(0,376,960,26,L,0,6)
    for x,c,q in((90,O,0),(390,V,0),(670,AM,1)):
        s+=pa(f'M{x+70} 230V190H{x+150}V230',sw=11)+rc(x,226,220,150,c,14,7)+pa(f'M{x+44} 226V376M{x+176} 226V376',sw=6)
        if q:s+=pa(f'M{x+150} 200L{x+210} 120',sw=5)+rc(x+90,50,190,84,P,8,6)+tl(x+185,86,'SEVERINO,|2017, p. 34',27,dy=34)
        else:s+=tx(x+110,170,'de quem?',36,O,f='YS')
    return s+tl(480,540,'anotação sem referência|é mala sem etiqueta',40,f='YS',dy=52)
def x_cao():
    s=pa('M0 500H960',sw=9)+arv(840,250,1.6)+pa('M840 330V500',sw=20,st=MD)
    s+=pes(280,280,1.35,MC,O)+pa('M330 400Q460 330 560 380',sw=7)
    s+=g(520,300,1,pa('M60 110H210Q240 110 236 150V200H206V164H96V200H66V150Q40 140 60 110Z',AM,7)+pa('M56 126L14 110Q-6 90 10 64L20 40L44 60H74L90 90V126Z',AM,7)+ci(38,82,6,T,0)+pa('M0 96h12',sw=8)+pa('M236 130Q270 120 262 90',sw=10)+rc(60,104,34,14,O,3,4))
    return s+tx(620,270,'seu tema',40,f='YS')+tx(480,580,'vocês vão passear juntos por meses',38,f='YS')
def x_panetone():
    s=pa('M60 500H900',sw=10)+pa('M120 300H400L372 500H148Z',MD,8)+pa('M110 310Q90 160 260 160T410 310Z',MC,8)+''.join(ci(x,y,10,c,4) for x,y,c in((180,250,O),(240,210,V),(310,240,O),(350,280,V),(260,280,L)))
    s+=pa('M160 320V496M210 320V496M260 320V496M310 320V496M360 320V496',sw=5)
    s+=g(430,300,.92,I['caneca']())+pa('M700 420Q770 390 800 430Q830 390 900 420V500Q830 470 800 500Q770 470 700 500Z',P,7)+pa('M800 430V500',sw=6)
    s+=''.join(pa(f'M{x} {y}l0 -22M{x-11} {y-11}h22',sw=5,st=O) for x,y in((90,90),(480,110),(640,200),(860,130),(760,280)))
    return s+tx(480,590,'dia de ler o que quiser',44,f='YS')
def x_capsula():
    s=rc(0,360,960,280,MC,0,0)+pa('M0 360H960',sw=8)+pa('M250 360H710L660 580H300Z',MD,8)
    s+=rc(340,400,280,140,O,14,8)+pa('M340 440H620',sw=7)+rc(420,460,120,50,P,6,5)+tx(480,496,'2037',36,f='YS')
    s+=fl(280,120,.8,r=-8)+rc(490,150,170,130,AM,8,6)+tl(575,204,'gravações|e tabelas',28,dy=36)+seta(480,300,480,385,O,12)
    s+=pes(810,170,1.15,AM,V)+pes(150,170,1.15,MC,IN)
    return s+tx(480,625,'o que sobrou hoje pode virar outro artigo',36,P,f='YS')
def x_regua():
    s=rc(100,30,120,520,AM,6,7)+''.join(pa(f'M100 {70+i*48}H{160 if i%2 else 140}',sw=6) for i in range(10))
    for y,t,c in((470,'1ª fala',RO),(330,'2ª fala',L),(170,'3ª fala',V)):s+=pa(f'M220 {y}H300',sw=6,e='stroke-dasharray="4 12"')+rc(300,y-36,230,72,c,10,6)+tx(415,y+13,t,38,f='YS')
    s+=pes(740,190,1.7,MC,O)+rc(660,440,170,110,MD,6,7)+pa('M700 380L680 330',sw=7)+ci(676,318,16,T,0)
    return s+tx(480,615,'cada apresentação ensina a seguinte',38,f='YS')
def x_virada():
    s=rc(0,30,960,480,T,0,0)
    for cx,cy,r,c in((170,170,90,O),(800,150,100,L),(860,370,60,AM),(110,390,60,V)):
        s+=''.join(pa(f'M{cx+r*.35*math.cos(k*.628):.0f} {cy+r*.35*math.sin(k*.628):.0f}L{cx+r*math.cos(k*.628):.0f} {cy+r*math.sin(k*.628):.0f}',sw=9,st=c if k%2 else P) for k in range(10))
    s+=rc(300,60,360,420,P,12,7)+tx(480,130,'2028',64,f='YS')
    for i,t in enumerate(('um artigo','uma revista','uma hora por dia')):s+=rc(334,174+i*92,46,46,LL,6,6)+tx(394,208+i*92,t,30,a='start',w=600)
    return s+tx(480,590,'três linhas cabem no ano',44,f='YS')
