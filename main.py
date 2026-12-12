from os import getenv,listdir
from bisect import*
i=getenv('MAKEFUN_INPUT_DIR','/input');o=getenv('MAKEFUN_OUTPUT_DIR','/output');f=listdir(i)[0]
a=list(map(int,open(i+'/'+f).read().split()));p=1;r=[]
for _ in[0]*a[0]:
 n=a[p];p+=1;t=[]
 for x in a[p:p+n]:j=bisect_left(t,x);t[j:j+1]=[x]
 p+=n;r+=len(t),
open(o+'/'+f[:-3]+'.out','w').write('\n'.join(map(str,r)))
