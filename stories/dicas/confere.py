"""python3 confere.py trimestre2 D2: procura cada citacao no texto dos livros (fora do repositorio)."""
import sys,re,glob;sys.path[:0]=['/home/claude/livros','.']
D=getattr(__import__(sys.argv[1]),sys.argv[2])
sys.argv=['x'];import cand
L='/home/claude/livros/';lim=lambda s:re.sub(r'\s+',' ',s)
tx=lim(' '.join(cand.limpa(open(f).read()) for f in glob.glob(L+'*.txt')+glob.glob(L+'ocr/*.txt'))).lower().replace('*','')
for d in D:
    for q in re.findall('“([^”]+)”',d[6]):
        q=q.replace('[...] ','').lower()
        if q not in tx:print('NAO ACHEI',d[1],'|',q)
        if len(q.split())>14:print('LONGA',d[1],len(q.split()))
print(len(D))
