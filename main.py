import bisect, glob
p,=glob.glob('/input/*.in')
f=open('/output'+p[6:-2]+'out', 'w')
for _ in range(next(a:=map(int, open(p).read().split()))):
    t=[]
    for x in map(next, [a]*next(a)):i=bisect.bisect(t, x-1);t[i:i+1]=x,
    print(len(t), file=f)
