import sys
from loi_all import V
for k in sys.argv[1:]:open(f"l_{k}.txt","w").write("\n".join(x[1] for x in V[k][1])+"\n")
