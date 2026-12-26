import sys,importlib,numpy as np
n=sys.argv[1];m=importlib.import_module('s'+n);from eng import render
print(n,'END',round(m.END,2),[round(x[0],2) for x in m.Q.S])
if len(sys.argv)>2:
  render('v'+n,m.scene,m.vo,m.END,only=[float(x) for x in sys.argv[2].split(',')] if ',' in sys.argv[2] else np.linspace(.1,m.END-.1,int(sys.argv[2])))
else:render('v'+n,m.scene,m.vo,m.END)
