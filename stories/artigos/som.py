import numpy as np,wave
S=48000
def faz(sai,D,raiz,prog,motivo,bpm,cortes,cliques,sem):
    N=int(S*D);L=np.zeros(N);R=np.zeros(N);g=np.random.default_rng(sem);B=60/bpm
    def poe(t,x,v,p=0):
        i=int(t*S)
        if i<0 or i>=N:return
        x=x[:N-i]*v;L[i:i+len(x)]+=x*np.sqrt((1-p)/2);R[i:i+len(x)]+=x*np.sqrt((1+p)/2)
    def filt(x,a,b):
        F=np.fft.rfft(x);f=np.fft.rfftfreq(len(x),1/S);return np.fft.irfft(F/(1+(f/b)**4)*((f/a)**2/(1+(f/a)**2)),len(x))
    T=lambda d:np.arange(int(d*S))/S
    n=lambda k:raiz*2**(k/12)
    def mar(t,k,v,p=0):  # marimba
        x=T(.75);f=n(k);poe(t,(np.sin(2*np.pi*f*x)*np.exp(-x*6.5)+.32*np.sin(2*np.pi*f*3.98*x)*np.exp(-x*22)+.1*np.sin(2*np.pi*f*9.2*x)*np.exp(-x*50))*np.minimum(x/.003,1),v,p)
    def cor(t,k,v,p=0):  # corda dedilhada
        x=T(.6);f=n(k);poe(t,sum(np.sin(2*np.pi*f*h*x)*np.exp(-x*(5+h*2.2))/h for h in range(1,7))*np.minimum(x/.002,1),v,p)
    def bai(t,k,v,d=.42):
        x=T(d);f=n(k)/2
        while f>150:f/=2
        poe(t,(np.sin(2*np.pi*f*x)+.6*np.sin(4*np.pi*f*x)+.3*np.sin(6*np.pi*f*x))*np.minimum(x/.006,1)*np.minimum((d-x)/.08,1)*np.exp(-x*2.2),v)
    x=T(.22);BUM=np.sin(2*np.pi*(52*x+38*(1-np.exp(-x*32))/32*1.6))*np.exp(-x*17)
    x=T(.16);PAL=filt(g.standard_normal(len(x)),900,5200)*(np.exp(-x*30)+.6*np.exp(-((x-.012)/.004)**2)+.5*np.exp(-((x-.024)/.004)**2))
    x=T(.07);CHO=filt(g.standard_normal(len(x)),5200,12000)*np.sin(np.pi*np.minimum(x/.05,1))**2
    AC={'I':(0,4,7),'V':(-5,-1,2),'vi':(-3,0,4),'IV':(-7,-3,0),'ii':(2,5,9),'iii':(4,7,11)}
    bar=4*B;fim=D-1.5;nb=int(fim//bar)
    for b in range(nb+1):
        c=AC[prog[b%4]];t0=.04+b*bar
        for i in range(8):
            t=t0+i*B/2
            if t>fim:break
            poe(t+(0 if i%2==0 else .012),CHO,.1 if i%2 else .055,.35)
            if i in(2,6):poe(t,PAL,.2,-.12)
            if b>0 and i in(0,4,5) :poe(t,BUM,.34 if i!=5 else .18)
            if i in(0,3,4,6):bai(t,c[0] if i!=6 else c[2],.13)
            if i in(1,3,5,7) and b>0:
                for j,k in enumerate(c):cor(t+j*.009,k+12,.075,-.35)
        for o,k,v in motivo[b%len(motivo)]:
            t=t0+o*B
            if t<fim:mar(t,k+12,.25*v,.18);mar(t+.0,k,.07*v,-.2)
        if b%4==3 and t0+3.5*B<fim:
            for i,k in enumerate((7,9,11,12)):mar(t0+(3+i*.25)*B,k+12,.1,.3)
    # acorde final
    for j,k in enumerate((0,4,7,12,16,19)):mar(fim+j*.045,k+(0 if j<3 else 0),.2,(j-2.5)*.14);cor(fim+j*.03,k,.07,-.2)
    bai(fim,0,.16,1.1);poe(fim,BUM,.34);poe(fim,PAL,.16)
    def risco(t,v):x=T(.45);poe(t,filt(g.standard_normal(len(x)),700,4200)*np.sin(np.pi*x/.45)**2,v)
    for t in cortes:risco(t-.05,.06)
    for t,a,c_,v in cliques:x=T(.12);poe(t,np.sin(2*np.pi*(a*x+(c_-a)*x*x/.24))*np.exp(-x*28)*np.minimum(1,x/.003),v)
    x=np.stack([L,R],1);e=x.copy()
    for d,a in((.027,.16),(.061,.1),(.11,.06)):
        m=int(d*S);e[m:]+=x[:-m][:,::-1]*a
    e*=np.minimum(1,(D-np.arange(N)/S)/.35)[:,None];e=np.tanh(e/np.abs(e).max()*1.5);e*=.85/np.abs(e).max()
    w=wave.open(sai,'wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(S);w.writeframes((e*32767).astype('<i2').tobytes());w.close()
M=[[[(0,4,1),(.75,7,.8),(1.5,9,1),(2.5,7,.9),(3,4,.8)],[(0,2,1),(.75,7,.8),(1.5,11,1),(2.5,7,.9),(3.25,2,.7)],[(0,4,1),(.5,9,.8),(1.5,12,1),(2.5,9,.9)],[(0,5,1),(.75,9,.9),(1.5,12,1),(2.25,9,.8)]],
[[(0,7,1),(.5,9,.8),(1,12,1),(2,9,.9),(2.75,7,.8)],[(0,4,1),(1,9,.9),(1.75,12,1),(2.75,9,.8)],[(0,5,1),(.5,9,.8),(1.5,12,1),(2.5,14,.9)],[(0,14,1),(.75,11,.9),(1.5,7,1),(2.25,11,.8)]],
[[(0,12,1),(.75,9,.8),(1.5,5,.9),(2.5,9,1)],[(0,12,1),(.75,7,.8),(1.5,4,.9),(2.5,7,1)],[(0,11,1),(.75,7,.8),(1.5,2,.9),(2.5,7,1)],[(0,12,1),(.5,9,.8),(1.5,4,.9),(2,9,1)]],
[[(0,4,1),(.5,4,.6),(1.5,7,1),(2,9,.9),(3,7,.8)],[(0,9,1),(.5,9,.6),(1.5,12,1),(2,9,.9)],[(0,9,1),(.5,9,.6),(1.5,14,1),(2,12,.9)],[(0,11,1),(.5,11,.6),(1.5,14,1),(2,11,.9)]]]
PR=[('I','V','vi','IV'),('I','vi','IV','V'),('IV','I','V','vi'),('I','vi','ii','V')]
def trilha(sai,i):
    r,b=((261.63,116),(246.94,118),(293.66,114),(277.18,120))[i%4]
    faz(sai,16.5,r,PR[(i+2)%4],M[(i+2)%4],b,(5.2,12),((.95,420,700,.08),(6.65,420,300,.08),(8.45,500,900,.09),(13.05,520,980,.12)),30+i)
