def bel(at,n=74,g=.12): add(mus,at,pl(n,'bell'),g)
def dan(at,n=69,g=.14): add(mus,at,pl(n,'string'),g)
def gio(a,b,g=.05): noise(a,b,220,760,g,.7)
def ma(a,b,g=.03,f0=330):
    global fx
    f=f0+24*np.sin(2*np.pi*.35*t)+6*np.sin(2*np.pi*5*t);ph=2*np.pi*np.cumsum(f)/sr
    fx+=((np.sin(ph)+.35*np.sin(1.5*ph))*np.clip(np.minimum((t-a)/.8,(b-t)/.6),0,1)*g)[:,None]
def buoc(a,b,g=.12,dt=.53):
    x=a+.1
    while x<b-.15: thud(x,g,85);x+=dt
def gao(a,b,g=.03): noise(a,b,3000,8000,g,.2)
def nuoc(a,b,g=.03): noise(a,b,300,1400,g,.6)
def L_(k): return sc(k)[1]-sc(k)[0]
