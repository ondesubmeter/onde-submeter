"""Ilustracoes de abril a junho de 2027."""
from cenas import *
MD='#8C5A3C';MC='#C98A66'
def pes(x,y,s=1,pele=AM,r=IN,cab=T):return g(x,y,s,pa('M-62 150V80Q-62 40 0 40Q62 40 62 80V150Z',r,6)+ci(0,0,44,pele)+pa('M-44 -4Q-44 -50 0 -50Q44 -50 44 -4Q20 -26 0 -26Q-20 -26 -44 -4Z',cab,4)+pa('M-20 6q5 6 10 0M10 6q5 6 10 0M-8 22q8 7 16 0',sw=4))
def casa(x,y,s,c,t=O):return g(x,y,s,rc(0,60,130,100,c,0,6)+pa('M-14 64L65 0L144 64Z',t,6)+rc(48,100,34,60,MD,0,5))
def arv(x,y,s=1,c=V):return g(x,y,s,rc(-9,40,18,60,MD,0,5)+ci(0,0,52,c))
@ic('chave')
def _():return ci(74,118,56,AM,9)+ci(74,118,20,P,8)+pa('M130 118H248M214 118V160M244 118V150',sw=20)+pa('M132 118H246M214 120V156M244 120V146',sw=8,st=AM)
@ic('panela')
def _():return pa('M40 96H220V180Q220 220 180 220H80Q40 220 40 180Z',O,8)+pa('M40 130H14M220 130H246',sw=14)+rc(28,78,204,24,O,10,8)+pa('M96 56Q80 36 98 14M150 56Q134 36 152 14',sw=8,st=IN)
@ic('ferram')
def _():return pa('M90 80V44Q90 24 110 24H150Q170 24 170 44V80',sw=13)+rc(16,80,228,136,O,14,8)+pa('M16 132H244',sw=8)+rc(108,116,44,36,AM,6,7)
@ic('mapa')
def _():return pa('M16 48L90 22L170 52L244 26V190L170 216L90 186L16 212Z',V,8)+pa('M90 22V186M170 52V216',sw=6)+pa('M46 160Q90 90 130 130T214 80',sw=8,st=O,e='stroke-dasharray="4 18"')+pa('M200 62L226 92M226 62L200 92',sw=9,st=O)
@ic('sinal')
def _():return rc(82,4,96,212,T,26,0)+ci(130,46,26,RO,5)+ci(130,110,26,AM,5)+ci(130,174,26,V,5)
@ic('tomate')
def _():return pa('M130 60C210 40 236 90 230 140C224 200 180 222 130 220C80 222 36 200 30 140C24 90 50 40 130 60Z',O,8)+pa('M130 62L92 42L122 40L130 10L142 40L172 44Z',V,6)+pa('M130 92V146L160 164',sw=11)
@ic('oculos')
def _():return pa('M12 96L40 60M248 96L220 60M108 118Q130 98 152 118',sw=10)+ci(62,124,50,AM,9)+ci(198,124,50,L,9)
@ic('barraca')
def _():return pa('M130 30L246 214H14Z',O,8)+pa('M130 30L170 214H90Z',T,6)+pa('M130 30L118 6M130 30L144 8',sw=9)
def y_banho():
    s=rc(40,40,400,470,V,20,6)+''.join(pa(f'M40 {40+i*94}H440',sw=3,st=P) for i in range(1,5))+pa('M96 250V90Q96 70 116 70H230V100',sw=16)+pa('M180 100H280L300 136H160Z',L,6)+''.join(pa(f'M{180+i*34} {164+j*60}v26',sw=9,st=IN) for i in range(4) for j in range(4))+tx(240,560,'1. ler',44,f='YS')
    s+=pa('M520 60V500',sw=5,st=T,e='stroke-dasharray="4 16"')+pa('M590 90H920',sw=16)+pa('M640 92H870V430H640Z',O,6)+pa('M640 370H870M640 396H870',sw=6,st=P)+pa('M654 430V456M700 430V456M746 430V456M792 430V456M838 430V456',sw=5)+tx(755,240,'toalha',40,f='YS')+tx(755,560,'2. escrever',44,f='YS')
    return s
def y_aereo():
    s=rc(60,190,840,430,V,26,6)+pa('M60 470C260 380 360 560 560 450S820 380 900 420',sw=46)+pa('M64 470C260 380 360 560 560 450S820 380 896 420',sw=34,st=P)
    for x,y,t in((150,280,'introdução'),(420,300,'argumento'),(700,270,'exemplo'),(300,560,'autores'),(690,540,'conclusão')):s+=rc(x-96,y-32,192,56,P,12,5)+tx(x,y+8,t,30)
    s+=g(480,96,1,pa('M-190 0H60Q130 0 150 24Q130 48 60 48H-150Z',P,6)+pa('M-190 0L-214 -52H-178L-140 0Z',O,6)+pa('M-40 26L-110 104H-66L40 34Z',O,6)+''.join(ci(-90+i*44,18,9,L,4) for i in range(4)))
    return s
def y_cone():
    l=[('Desigualdade na educação',LL,860),('Quem sai da escola antes do fim',L,700),('Quem sai do ensino noturno',IN,540),('Quem trabalha e sai do noturno',O,430)];s=''
    for i,(t,c,w) in enumerate(l):
        y=30+i*124;W=l[i+1][2] if i<3 else 300;s+=pa(f'M{480-w/2} {y}H{480+w/2}L{480+W/2} {y+124}H{480-W/2}Z',c)
        s+=tl(480,y+72,t,36 if i<2 else 33) if i<3 else tl(480,y+52,'Quem trabalha|e sai do noturno',32,dy=40)
    return s+pa('M480 530V572M462 556L480 576L498 556',sw=8,st=O)+tx(480,624,'cabe em um artigo',38,f='YS')
def y_copias():
    s='';o=['1','.7','.4']
    for i,(t,u) in enumerate([('O documento','a ata, a carta'),('Quem leu','um artigo sobre ela'),('Quem ouviu falar','um resumo do artigo')]):
        x=40+i*320;s+=f'<g opacity="{o[i]}">'+fl(x+20,60,1.05,''.join(pa(f'M24 {62+k*32}'+'q12 -9 24 0t24 0t24 0t24 0'+('t24 0' if k%2 else ''),sw=7,st=T if i==0 else T,e='' if i==0 else f'stroke-dasharray="{30-i*10} {i*14}"') for k in range(5)),r=[0,4,-6][i])+'</g>'+tx(x+120,380,t,38,f='YS')+tx(x+120,424,u,30,w=500)
        if i<2:s+=seta(x+252,180,x+312,180,O,9)
    return s+rc(100,480,360,110,V,18)+tl(280,528,'primeira mão:|vá até ela',34,dy=42)+rc(500,480,360,110,RO,18)+tl(680,528,'segunda mão:|confira',34,dy=42)
def y_ditado():
    s=ba(40,40,420,230,AM)+tl(250,120,'“Quem quer|arranja tempo.”',46,f='YS',dy=62)+tx(250,350,'senso comum',38,f='YS')+seta(480,160,560,160,O,10)
    s+=rc(590,30,330,300,P,18,6)+tl(755,90,'Horas por dia',34)
    for i,(t,w,c) in enumerate([('trabalho',230,O),('ônibus',110,L),('estudo',50,V)]):s+=rc(620,120+i*66,w,44,c,6,5)+(tx(620+w/2,152+i*66,t,28) if w>100 else tx(690,152+i*66,t,28,a='start'))
    return s+tx(755,384,'pesquisa',38,f='YS')+pes(300,450,1,r=IN)+pes(480,450,1,MC,O)+pes(660,450,1,'#5E3B28',V)
def y_espelho():
    s=pa('M60 60Q60 20 100 20H340Q380 20 380 60V420H60Z',LL,8)+pes(220,230,1.15)+pa('M90 110L160 40M90 170L220 40',sw=8,st=P)+rc(40,420,360,30,MD,8)
    s+=rc(540,20,380,400,V,0,8)+casa(590,200,1,P)+pes(810,240,.9,MC,O)+pa('M730 20V420M540 220H920',sw=12)+rc(520,420,420,30,MD,8)
    return s+tl(220,520,'escrever para si|é espelho',38,f='YS',dy=50)+tl(730,520,'escrever para o leitor|é janela',38,f='YS',dy=50)
def y_seis():
    return ci(480,322,146,P,8)+tx(480,424,'6',290,O,f='YS')+pes(480,14,.88,r=IN)+ba(620,20,280,100,L,lado=-1)+tx(760,84,'É um nove.',38)+pes(480,530,.78,MC,V)+ba(620,470,280,100,V,lado=-1)+tx(760,534,'É um seis.',38)+pes(130,230,.95,'#5E3B28',RO)+ba(30,20,250,130,RO)+tl(155,76,'Depende de|onde olho.',34,dy=44)+tl(160,480,'o mesmo tema,|outra pergunta',36,f='YS',dy=48)
def y_planta():
    s=rc(110,20,740,520,R,8,7)+''.join(pa(f'M{110+i*37} 20V540',sw=1.5,st=IN) for i in range(1,20))+''.join(pa(f'M110 {20+i*37}H850',sw=1.5,st=IN) for i in range(1,14))
    s+=pa('M160 70H800V490H160Z',sw=9,st=P)+pa('M420 70V240M420 300V490M420 330H620M680 330H800',sw=9,st=P)
    s+=tl(290,250,'1|Introdução',40,P,f='YS',dy=50)+tl(610,180,'2|O que já se sabe',38,P,f='YS',dy=48)+tl(610,400,'3 e 4|Método e achados',36,P,f='YS',dy=46)+rc(210,470,120,40,O,0,5)+tx(270,590,'entrada',34,f='YS')+tx(640,590,'sumário é planta baixa',38,f='YS')
    return s
def y_bike():
    s=ci(270,430,130,'none',14)+ci(690,430,130,'none',14)+''.join(pa(f'M{x} 430L{x+118*math.cos(a):.0f} {430+118*math.sin(a):.0f}',sw=4) for x in(270,690) for a in [k*math.pi/4 for k in range(8)])
    s+=pa('M270 430L390 230H620L480 430ZM390 230L480 430M620 230L690 430M620 230L600 160H660M390 230L376 190M340 184H416',sw=20)+pa('M270 430L390 230H620L480 430ZM390 230L480 430M620 230L690 430',sw=9,st=O)+ci(480,430,30,AM,7)+pa('M480 430L516 482M500 484H536M480 430L444 378M426 376H460',sw=10)
    s+=g(800,150,2.1,s_lamp())+pa('M700 160Q740 220 772 206',sw=8)+''.join(pa(f'M{800+104*math.cos(a):.0f} {130+104*math.sin(a):.0f}L{800+134*math.cos(a):.0f} {130+134*math.sin(a):.0f}',sw=9,st=O) for a in(-2.6,-2,-1.4,-.8,-.2))
    return s+tl(180,90,'pedalar =|escrever',38,f='YS',dy=48)+tx(480,620,'a ideia acende com o movimento',38,f='YS')
def y_prato():
    s=ci(480,300,280,P,8)+ci(480,300,220,LL,5);a=0
    for v,c,t in((90,V,'concorda'),(90,AM,'discorda'),(90,L,'é recente'),(90,O,'é clássico')):
        A,B=math.radians(a-90),math.radians(a+v-90);M=(A+B)/2;s+=pa(f'M480 300L{480+205*math.cos(A):.0f} {300+205*math.sin(A):.0f}A205 205 0 0 1 {480+205*math.cos(B):.0f} {300+205*math.sin(B):.0f}Z',c,6)+tx(480+118*math.cos(M),300+118*math.sin(M)+10,t,32);a+=v
    return s+pa('M90 60V200M60 60V150Q60 200 90 200Q120 200 120 150V60M90 200V560',sw=16)+pa('M870 560V60Q940 130 930 300H870',P,14)+tx(480,630,'um prato só de concordância engana',36,f='YS')
def y_tenda():
    s=pa('M40 440L230 90L420 440M230 90V440M136 264H324',sw=20)+pa('M40 440L230 90L420 440M230 90V440M136 264H324',sw=9,st=MC)+tl(230,220,'',30)
    for x,y,t in((230,60,'tese'),(90,250,'razão'),(372,250,'prova')):s+=rc(x-74,y-32,148,54,AM,12,5)+tx(x,y+8,t,32)
    s+=seta(450,260,530,260,O,10)+pa('M540 440L730 90L920 440Z',O,8)+pa('M730 90L790 440H670Z',T,6)+pa('M560 402L700 146M604 420L716 170',sw=6,st=AM)
    return s+pa('M20 446H940',sw=10)+tl(230,530,'primeiro o raciocínio',38,f='YS')+tl(730,530,'depois o texto',38,f='YS')
def y_chave():
    s=fl(50,60,2)+rc(90,150,220,60,O,6,0,e='opacity=".45"')+tl(240,600,'o artigo responde',38,f='YS')
    s+=pa('M560 200V130Q560 30 690 30Q820 30 820 130V200',sw=30)+pa('M560 200V130Q560 30 690 30Q820 30 820 130V200',sw=12,st=L)+rc(500,200,380,290,AM,26,8)+tx(690,410,'?',190,O,f='YS')+tl(690,560,'a qual pergunta?',40,f='YS')
    return s+pa('M400 330H470M446 306L472 330L446 354',sw=10,st=R)
def y_metro():
    s=''
    for d,c in(('M60 120H420L560 260H900',O),('M60 330H900',R),('M60 540H380L560 360H640L760 480V600',V)):s+=pa(d,sw=30)+pa(d,sw=18,st=c)
    for x,y,t,dy in((110,120,'ter uma ideia geral',-36),(400,120,'',0),(860,260,'mapa do tema',-36),(110,330,'achar um dado',-36),(520,330,'',0),(110,540,'entender a fundo',-36),(760,540,'',0)):
        s+=ci(x,y,20,P,7)+(tx(x+(0 if x>200 else -24)+(40 if x==760 else 0),y+(12 if x==760 else dy),t,33,a='start' if x<200 or x==760 else 'end' if x==860 else 'middle') if t else '')
    return s+ci(570,330,34,P,9)+tx(716,404,'você está aqui',32,a='start',f='YS')+tx(330,178,'resumos',33)+tx(730,590,'texto inteiro',33,a='end')
def y_termo():
    s=rc(60,20,400,560,P,24,6)+rc(500,20,400,560,P,24,6)+rc(60,20,400,86,O,24,6)+rc(500,20,400,86,V,24,6)+tx(260,78,'Quantitativa',42,f='YS')+tx(700,78,'Qualitativa',42,f='YS')
    s+=rc(230,140,60,280,LL,30,6)+ci(260,430,52,O,6)+rc(246,230,28,200,O,6,0)+''.join(pa(f'M300 {170+i*46}H330',sw=6) for i in range(5))+tx(376,300,'38,5',38,f='YS')+tl(260,524,'quanto mede?',36)
    return s+pes(620,240,.95,MC,L)+ba(676,130,200,130,AM,lado=-1)+tl(776,186,'Dói quando|eu acordo.',30,dy=38)+rc(580,420,240,36,L,8,5)+tl(700,524,'como é viver isso?',36)
def y_mergulho():
    s=pa('M0 90Q40 70 80 90T160 90T240 90T320 90T400 90T480 90T560 90T640 90T720 90T800 90T880 90T960 90V270H0Z',L,0)+rc(0,268,960,190,IN,0,0,st='none')+rc(0,456,960,184,R,0,0,st='none')+pa('M340 84H620L580 120H380ZM480 84V10L560 66H480',O,6)
    for y,t,u,c in((190,'Exploratória','o que tem aqui?',T),(370,'Descritiva','como é?',T),(556,'Explicativa','por que acontece?',P)):s+=tx(50,y,t,46,c,a='start',f='YS')+tx(50,y+44,u,33,c,a='start')
    for x,y in((600,180),(730,350),(860,540)):s+=g(x,y,1,ci(0,0,34,AM)+rc(-26,-16,52,26,L,12,5)+pa('M-14 34Q-70 60 -110 40M-20 40Q-60 90 -110 84',sw=16)+pa('M-14 34Q-70 60 -110 40M-20 40Q-60 90 -110 84',sw=6,st=O)+ci(44,-34,8,P,4)+ci(60,-60,12,P,4))
    return s
def y_vila():
    s=pa('M0 470Q240 420 480 470T960 460V640H0Z',V,6)+casa(60,250,1.3,P)+casa(330,220,1.4,AM,IN)+casa(740,260,1.25,RO)+arv(280,350,.9)+arv(700,330,1)
    s+=pa('M560 380L660 540H460Z',O,7)+pa('M560 380L590 540H530Z',T,5)+pes(400,470,.8,r=L)+pes(250,480,.8,MC,O)+fl(700,500,.42,r=8)
    return s+ba(70,60,360,100,P)+tx(250,124,'Fica para o café?',38)+tx(690,120,'morar um pouco|na pergunta'.split('|')[0],38,f='YS')+tx(690,168,'na pergunta',38,f='YS')
def y_acao():
    s=pa('M240 200A260 220 0 0 1 720 200M760 300A260 220 0 0 1 560 520M400 520A260 220 0 0 1 200 300',sw=14,st=O)
    for d in('M702 164L724 206L678 212','M602 536L556 522L584 482','M172 336L198 294L228 332'):s+=pa(d,sw=14,st=O)
    for x,y,t,c in((480,80,'Entender',L),(800,250,'Combinar',AM),(480,540,'Agir junto',V),(160,250,'Avaliar',RO)):s+=rc(x-126,y-46,252,92,c,22,6)+tx(x,y+14,t,42,f='YS')
    return s+pes(400,270,.8)+pes(480,250,.8,MC,O)+pes(560,270,.8,'#5E3B28',V)
def y_arvore():
    s=''.join(arv(60+i*120,150+(i%2)*40,.8,L) for i in range(8))+''.join(arv(110+i*150,330+(i%2)*40,.9,L) for i in range(6))
    s+=ci(480,330,200,P,14)+rc(456,390,48,110,MD,0,6)+pa('M400 260A90 90 0 1 1 560 260A80 80 0 0 1 540 400H420A80 80 0 0 1 400 260Z',V,6)+ci(440,300,15,O,5)+ci(520,270,15,O,5)+ci(490,350,15,O,5)+pa('M624 470L740 590',sw=44)+pa('M632 478L734 584',sw=24,st=MC)
    return s+tx(220,610,'um caso, bem de perto',38,f='YS')
def y_conversa():
    s=rc(60,470,840,34,MD,8)+pa('M140 504V630M820 504V630',sw=16)
    for x,c,t,a in((150,O,'1968','A'),(370,L,'1996','B'),(590,V,'2020','C')):s+=rc(x-80,220,160,220,c,10,6)+rc(x-56,250,112,60,P,6,4)+tx(x,293,t,36,f='YS')+pa(f'M{x-26} 350q6 7 12 0M{x+14} 350q6 7 12 0M{x-12} 380q12 10 24 0',sw=5)+pa(f'M{x-40} 440V468M{x+40} 440V468',sw=10)
    s+=ba(60,60,190,90,P)+tx(155,118,'Eu acho...',32)+ba(290,40,200,100,P)+tx(390,102,'Discordo!',32)+ba(520,60,190,90,P)+tx(615,118,'E hoje?',32)+pes(810,310,1,MC,RO)+ba(740,120,200,96,AM,lado=-1)+tx(840,180,'Posso falar?',31)
    return s+tx(480,600,'os livros conversam, e você entra',38,f='YS')
def y_sopa():
    s=pa('M120 240H620V480Q620 590 510 590H230Q120 590 120 480Z',O,8)+pa('M120 330H60M620 330H680',sw=26)+f'<ellipse cx="370" cy="240" rx="250" ry="58" fill="{AM}" stroke="{T}" stroke-width="8"/>'
    for x,y,c in((240,240,V),(310,262,R),(390,226,V),(450,256,O),(520,240,R),(300,216,O)):s+=ci(x,y,14,c,4)
    s+=pa('M790 100L560 40',sw=20)+f'<ellipse cx="820" cy="130" rx="84" ry="50" fill="{P}" stroke="{T}" stroke-width="7" transform="rotate(16 820 130)"/><ellipse cx="820" cy="124" rx="62" ry="30" fill="{AM}" stroke="{T}" stroke-width="4" transform="rotate(16 820 124)"/>'+ci(796,116,12,V,4)+ci(836,132,12,R,4)+ci(826,110,10,O,4)
    return s+tx(370,460,'população',46,f='YS')+tx(820,240,'amostra',42,f='YS')+tl(810,400,'mexa bem|antes de provar',36,f='YS',dy=48)
def y_docs():
    s=rc(80,300,800,320,MC,10,8)+pa('M80 300L30 220H410L480 300ZM880 300L930 220H550L480 300Z',MC,7)
    s+=g(150,60,1,rc(0,0,190,210,P,4,6)+tx(95,44,'JORNAL',36,f='YS')+pa('M14 58H176',sw=5)+rc(16,74,76,60,L,2,4)+lin(106,84,68)+lin(106,108,68)+lin(16,156,158)+lin(16,180,130),-9)+g(390,20,1,rc(0,0,180,200,P,4,6)+rc(16,16,148,124,V,2,5)+pes(90,70,.42,r=O),5)+g(620,60,1,rc(0,0,200,140,AM,6,6)+pa('M0 6L100 78L200 6',sw=6)+ci(100,84,18,O,5),-6)
    s+=ci(700,240,54,T,0)+ci(700,240,18,O,4)
    return s+rc(350,410,260,90,P,8)+tx(480,470,'arquivo',46,f='YS')
def y_teste():
    s=''
    for x,o in((60,0),(200,0),(340,0)):pass
    s+=rc(60,330,330,60,MD,10,6)+pa('M90 330Q90 250 160 250Q230 250 230 330',AM,6)+ci(140,290,8,MD,3)+ci(180,300,8,MD,3)+pa('M170 250Q186 210 166 180M210 250Q226 210 206 180',sw=6,st=O)+tl(225,470,'uma fornada|pequena primeiro',38,f='YS',dy=48)+pes(320,170,.9,MC,V)+ba(60,20,230,100,V)+tx(175,84,'Falta sal!',36)
    s+=seta(440,300,530,300,O,11)
    for j in range(3):
        s+=rc(570,130+j*150,340,20,MD,4,5)
        for i in range(4):x=590+i*78;s+=pa(f'M{x} {130+j*150}Q{x} {76+j*150} {x+33} {76+j*150}Q{x+66} {76+j*150} {x+66} {130+j*150}Z',AM,5)
    return s+tl(740,520,'depois, a festa|inteira',38,f='YS',dy=48)
def y_obra():
    s=rc(280,120,330,450,L,0,7)+''.join(rc(320+i%3*92,160+i//3*110,60,70,P if i not in(4,8) else AM,4,5) for i in range(12) if i<9)+rc(400,490,90,80,MD,0,6)+rc(280,60,330,60,P,0,6,e='stroke-dasharray="16 14"')
    s+=pa('M640 60V570M740 60V570M640 160H740M640 280H740M640 400H740M640 60L740 160M740 160L640 280M640 280L740 400',sw=9,st=T)+pa('M100 570V40H470M100 40L60 100M400 40V100',sw=14)+rc(360,100,80,50,O,4,6)+pa('M60 570H820',sw=12)
    s+=pes(690,-6+36,.55,AM,O)+pa('M850 330L920 470H780Z',AM,8)+pa('M850 380V424',sw=12)+ci(850,446,6,T,0)
    return s+tx(440,626,'teoria em obras, aberta à visitação',38,f='YS')
def y_pontet():
    s=pa('M0 380H190V640H0Z',V,7)+pa('M770 380H960V640H770Z',V,7)+rc(170,360,620,34,O,6,7)+''.join(pa(f'M{190+i*97} 394L{238+i*97} 460L{287+i*97} 394',sw=8) for i in range(6))+pa('M238 460H723',sw=8)
    for x,h,t in((290,90,'1 t'),(430,120,'5 t'),(590,160,'10 t')):s+=pa(f'M{x-h*.5} 360L{x-h*.36} {360-h}H{x+h*.36}L{x+h*.5} 360Z',IN,6)+pa(f'M{x-18} {360-h}Q{x-18} {360-h-34} {x} {360-h-34}Q{x+18} {360-h-34} {x+18} {360-h}',sw=8)+tx(x,360-h*.36,t,34,P,f='YS')
    return s+ba(30,60,260,110,AM)+tx(160,130,'Aguenta?',42,f='YS')+tl(480,560,'quem confia na ideia|põe peso em cima dela',38,f='YS',dy=50)
def y_lentes():
    s=''
    for x,c,t in((250,O,'sua história'),(710,IN,'sua época')):s+=ci(x,250,184,c,14)+f'<circle cx="{x}" cy="250" r="176" fill="{P}" opacity=".45"/>'+casa(x-90,150,1.3,c if c==O else L)+arv(x+100,260,.8)+tx(x,520,t,40,f='YS')
    return s+pa('M430 230Q480 190 530 230M66 230L10 150M894 230L950 150',sw=20)+tx(480,606,'ninguém pesquisa sem óculos: diga quais são os seus',34,w=500)
def y_caixa():
    s=pa('M330 300V230Q330 200 360 200H600Q630 200 630 230V300',sw=22)+rc(130,300,700,300,O,18,8)+pa('M130 400H830',sw=8)+rc(430,370,100,66,AM,8,7)+tx(480,530,'método',56,f='YS')
    for x,t,c,r in((190,'entrevista',L,-8),(420,'documentos',V,3),(650,'questionário',RO,8)):s+=g(x,120,1,rc(-110,-40,250,72,c,14,6)+tx(15,8,t,34),r)+pa(f'M{x+20} 170V280',sw=6,st=T,e='stroke-dasharray="3 14"')
    return s
def y_limite():
    s=pa('M40 60L250 20L480 70L710 20L920 60V560L710 520L480 570L250 520L40 560Z',P,7)+pa('M250 20V520M480 70V570M710 20V520',sw=4,st=L)
    s+=pa('M130 180Q220 100 360 150Q470 190 440 300Q420 420 280 430Q140 420 110 320Q90 240 130 180Z',V,6)+tl(280,270,'o que eu|estudei',40,f='YS',dy=50)+pa('M560 200Q650 130 760 180Q860 240 830 350Q790 450 670 440Q550 420 540 320Q530 250 560 200Z',sw=7,st=T,e='stroke-dasharray="6 18"')+tl(690,300,'fica para|depois',40,f='YS',dy=50)+tx(480,626,'todo mapa tem borda',38,f='YS')
    return s+pa('M430 470Q500 500 560 470',sw=8,st=O,e='stroke-dasharray="4 18"')
def y_peca():
    s=''
    for i in range(12):
        x=150+i%4*165;y=30+i//4*165
        if i==6:s+=rc(x,y,165,165,T,0,6,e='opacity=".9"')+tx(x+82,y+118,'?',110,AM,f='YS');continue
        s+=rc(x,y,165,165,[L,V,RO,LL][(i+i//4)%4],0,6)+lin(x+34,y+66,96,s=8,o=.6)+lin(x+34,y+96,66,s=8,o=.6)
    return s+g(800,410,1.05,rc(0,0,150,150,O,0,7)+tl(75,66,'o seu|estudo',34,f='YS',dy=42),12)+pa('M800 400Q760 330 690 290',sw=9,st=O,e='stroke-dasharray="4 18"')+tx(400,600,'cada quadro é um estudo já feito',38,f='YS')
def y_xis():
    s=fl(230,0,2.6,tx(24,46,'Introdução',22,a='start',f='YS')+''.join(lin(24,72+i*20,[136,142,120,142,136,142,90][i],s=5,o=.45) for i in range(7))+rc(16,204,158,0,O,0,0))
    s+=rc(262,500,430,80,AM,8,6)+tx(477,552,'“O objetivo é...”',38,f='YS')+pa('M130 110Q60 240 150 330T200 520',sw=10,st=O,e='stroke-dasharray="4 20"')+pa('M196 510L240 554M240 510L196 554',sw=16,st=O)
    return s+tl(745,380,'quase sempre|no último|parágrafo',33,a='start',f='YS',dy=46)+pa('M800 520L710 545',sw=9)+pino_em(130,100)
def pino_em(x,y):return g(x-40,y-104,.85,pino(O))
def y_termo2():
    s=fl(180,0,2.6,tx(24,44,'Termo de',17,a='start',f='YS')+tx(24,66,'consentimento',17,a='start',f='YS')+''.join(lin(24,92+i*20,[142,130,142,100][i],s=5) for i in range(4))+pa('M24 206H120',sw=3))
    s+=pa('M250 520q30 -60 50 -10t50 -20t60 10t50 -20',sw=8,st=R)+g(500,500,1.5,pa('M0 0L70 -92L94 -74L24 18L-6 24Z',O)+pa('M56 -74L80 -56',sw=4))
    for i,(t,c) in enumerate([('Entendi.',V),('Posso parar.',AM),('Meu nome não sai.',L)]):s+=ba(690-(i==2)*30,40+i*150,(240,240,270)[i],96,c,lado=-1)+tx((810,810,795)[i],100+i*150,t,30)
    return s
def y_alianca():
    s=f'<circle cx="370" cy="270" r="190" fill="none" stroke="{T}" stroke-width="58"/><circle cx="370" cy="270" r="190" fill="none" stroke="{O}" stroke-width="42"/><circle cx="600" cy="270" r="190" fill="none" stroke="{T}" stroke-width="58"/><circle cx="600" cy="270" r="190" fill="none" stroke="{V}" stroke-width="42"/>'
    s+=pa('M560.500 415A190 190 0 0 0 555 120',sw=58,e='opacity="0"')+tl(290,284,'quanto?',40,f='YS',dy=46)+tl(682,284,'por quê?',40,f='YS',dy=46)+tx(485,282,'+',90,f='YS')
    return s+tl(485,560,'juntos, contam|a história inteira',40,f='YS',dy=52)
def y_escada():
    s=pa('M60 580H160V480H260V380H360V280H460V600H60Z',V,7)+pa('M500 280H600V380H700V480H800V580H900V600H500Z',L,7)
    s+=seta(100,420,330,190,O,14)+seta(640,190,870,420,R,14)+rc(330,40,300,100,P,16)+tx(480,104,'lei geral',44,f='YS')+tl(230,632,'casos',36,f='YS')+tl(740,632,'casos',36,f='YS')
    return s+tx(150,200,'indução',44,f='YS')+tx(830,200,'dedução',44,f='YS')
def y_traducao():
    s=rc(90,150,250,360,O,12,7)+tl(215,280,'Les|Misérables',38,f='YS',dy=48)+rc(620,150,250,360,V,12,7)+tl(745,280,'Os|Miseráveis',38,f='YS',dy=48)
    s+=pa('M350 330C420 250 540 250 610 330',sw=30)+pa('M350 330C420 250 540 250 610 330',sw=16,st=AM)+ba(380,60,200,120,P)+tl(480,112,'nome do|tradutor',32,dy=40)
    return s+tx(215,570,'original',38,f='YS')+tx(745,570,'tradução',38,f='YS')+tx(480,420,'quem fez a ponte',29,w=500)+tx(480,460,'também assina',29,w=500)
def y_bume():
    s=g(180,440,2.4,s_aviao())+pa('M300 400C560 180 900 160 860 340C820 480 560 440 380 470',sw=10,st=O,e='stroke-dasharray="5 22"')+pa('M410 440L376 472L416 496',sw=11,st=O)
    s+=rc(690,40,230,130,P,12,6)+pa('M690 46L805 120L920 46',sw=6)+tx(530,112,'“Não desta vez.”',36,f='YS')+tl(620,330,'ajuste',38,f='YS')
    return s+tx(480,610,'voltar faz parte do voo',42,f='YS')
def y_farol():
    s=rc(120,10,220,520,T,50,0)+pa('M230 530V640',sw=30)
    for y,c,t,u in((100,V,'Aceito','raro na primeira vez'),(270,AM,'Com mudanças','responda ponto por ponto'),(440,RO,'Recusado','leia, ajuste e tente outra')):s+=ci(230,y,66,c,6)+pa(f'M306 {y}H400',sw=7)+tx(420,y-4,t,46,a='start',f='YS')+tx(420,y+42,u,33,a='start',w=500)
    return s
def y_barco():
    s=pa('M0 430Q40 410 80 430T160 430T240 430T320 430T400 430T480 430T560 430T640 430T720 430T800 430T880 430T960 430V640H0Z',IN,0)+pes(340,220,1.1)+pes(600,220,1.1,MC,O)+pa('M130 370H830L740 500H220Z',MC,8)+pa('M170 420H794',sw=6)
    s+=pa('M400 300L240 520M540 300L700 520',sw=18)+pa('M400 300L240 520M540 300L700 520',sw=7,st=AM)+pa('M250 490L200 560L236 576L272 510ZM690 490L740 560L704 576L668 510Z',AM,6)
    return s+tl(480,626,'quem assina, rema',44,P,f='YS')+tx(340,90,'autora',36,f='YS')+tx(600,90,'coautor',36,f='YS')
def y_receita():
    s=rc(60,30,420,560,P,14,7)+tx(270,100,'Projeto',50,f='YS')+pa('M100 126H440',sw=5)
    for i,t in enumerate(['1 pergunta','1 punhado de leituras','1 método que caiba','1 calendário folgado']):s+=ci(116,184+i*62,11,O,4)+tx(146,195+i*62,t,32,a='start',w=500)
    s+=tx(100,470,'Misture e prove',34,a='start',f='YS')+tx(100,516,'com a orientação.',34,a='start',f='YS')
    return s+g(560,230,1.45,I['panela']())+pa('M760 120L880 40',sw=22)+pa('M700 180Q720 130 770 110',sw=0)+tx(740,610,'ordem ajuda',40,f='YS')
def y_tomates():
    s=''
    for i in range(4):x=40+i*170;s+=g(x,90,.6,I['tomate']())+tx(x+78,270,'escreve',30,w=500)+(ci(x+162,160,9,V,4) if i<3 else '')
    return s+g(730,60,.85,I['cafe']())+tx(840,290,'pausa longa',34,f='YS')+pa('M60 340H900',sw=6)+tl(480,410,'Entre um e outro: levante, beba água,|olhe pela janela.',38,f='YS',dy=54)+rc(180,520,600,84,AM,20)+tx(480,574,'a pausa também é trabalho',38,f='YS')
def y_garrafa():
    s=pa('M0 400Q40 380 80 400T160 400T240 400T320 400T400 400T480 400T560 400T640 400T720 400T800 400T880 400T960 400V640H0Z',IN,0)+ci(800,110,64,AM)
    s+=g(330,360,1,pa('M-190 -56H70Q110 -56 130 -30H200V30H130Q110 56 70 56H-190Q-214 56 -214 30V-30Q-214 -56 -190 -56Z',V,8)+rc(196,-26,44,52,MC,6,6)+rc(-150,-34,210,68,P,8,5)+tx(-45,10,'Olá, professora',27),-8)
    s+=ba(420,60,300,110,P)+tx(570,128,'uma semana...',36,f='YS')+tl(480,540,'sem resposta?|escreva de novo, com gentileza',38,P,f='YS',dy=52)
    return s
