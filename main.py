import os
E=os.environ.get;I=E('MAKEFUN_INPUT_DIR')or'/input';O=E('MAKEFUN_OUTPUT_DIR')or'/output'
f=os.listdir(I)[0];t=iter(open(I+'/'+f).read().split());a=[]
for _ in[0]*int(next(t)):
 R,C=int(next(t)),int(next(t));s=''.join(next(t)for _ in[0]*R);q=[s.find('S')];v={q[0]:0}
 for p in q:
  for x in p-1,p+1,p-C,p+C:
   if 0<=x<R*C and x not in v and s[x]!='#'and abs(x%C-p%C)+abs(x//C-p//C)<2:v[x]=v[p]+1;q+=x,
 a+=v.get(s.find('E'),-1),
os.makedirs(O,exist_ok=1);o=O+'/'+f.rsplit('.',1)[0]+'.out';open(o,'w').write('\n'.join(map(str,a))+'\n');os.chmod(o,420)
