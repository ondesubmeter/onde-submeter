"""Stories das editorias de terca, quinta, sexta e sabado (20h) e de domingo (12h). Roteiros em roteiros.json.

python3 gerar.py ver          folha com tres quadros de cada um (previa.png)
python3 gerar.py grava [NOME] video, ate.txt e hora.txt em stories/avisos/DATA-TIPO-NOME/
Pula os que ja existem. Precisa de playwright (chromium), numpy, Pillow e ffmpeg.
"""
import json,os,subprocess,sys
from datetime import date,timedelta
from pathlib import Path
from PIL import Image
from playwright.sync_api import sync_playwright
import som
AQUI=Path(__file__).resolve().parent;os.chdir(AQUI)
V=json.loads(Path('roteiros.json').read_text());m=sys.argv[1]
def abre(b,d):
    g=b.new_page(viewport=dict(width=1080,height=1920));g.on('pageerror',lambda e:print('ERRO',d['nome'],e));g.goto((AQUI/'v.html').as_uri())
    for _ in(0,1):a=g.evaluate('v=>pronto(v)',d);g.wait_for_timeout(350);g.evaluate('document.fonts.ready')
    if a:print(d['nome'],a)
    return g
with sync_playwright() as p:
    b=p.chromium.launch(args=['--allow-file-access-from-files']);L=[]
    for i,d in enumerate(V):
        if len(sys.argv)>2 and d['nome'] not in sys.argv[2:]:continue
        q=AQUI.parent/'avisos'/f"{d['data']}-{d['tipo']}-{d['nome']}"
        if m=='grava' and (q/'1.mp4').exists():continue
        g=abre(b,d)
        if m=='ver':
            for t in(4.7,11.4,15.5):g.evaluate('t=>seek(t)',t);g.screenshot(path='_f.png');L.append(Image.open('_f.png').convert('RGB').resize((360,640)))
            g.close();continue
        q.mkdir(parents=True,exist_ok=True);som.trilha(f'_{os.getpid()}.wav',i)
        f=subprocess.Popen(['ffmpeg','-v','error','-y','-f','image2pipe','-c:v','mjpeg','-framerate','30','-i','-','-i',f'_{os.getpid()}.wav','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-crf','23','-preset','medium','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:a','aac','-b:a','128k','-shortest','-movflags','+faststart',f'_{os.getpid()}.mp4'],stdin=-1)
        for k in range(round(d['dur']*30)):g.evaluate('t=>seek(t)',k/30);f.stdin.write(g.screenshot(type='jpeg',quality=92))
        f.stdin.close();assert f.wait()==0;os.rename(f'_{os.getpid()}.mp4',q/'1.mp4')
        (q/'ate.txt').write_text(str(date.fromisoformat(d['data'])+timedelta(1))+'\n');(q/'hora.txt').write_text(f"{d['hora']}\n");g.close();print(q.name,flush=True)
    if L:
        W=Image.new('RGB',(12*368,-(-len(L)//12)*648),'#777')
        for i,f in enumerate(L):W.paste(f,(i%12*368+4,i//12*648+4))
        W.save('previa.png')
for x in('_f.png',f'_{os.getpid()}.wav'):Path(x).unlink(missing_ok=True)
