def get2n(n):
    ret=0
    while n!=1:
        n//=2
        ret+=1
    return ret

l=[2**i for i in range(19,-1,-1)]
K=int(input())

v=[]
k=K
for i in l:
    if i<=k:
        v.append(i)
        k-=i

if len(v)==1:
    print(K,0)
else:
    a=v[0]*2
    b=get2n(v[0])+1 - get2n(v[-1])
    print(a,b)