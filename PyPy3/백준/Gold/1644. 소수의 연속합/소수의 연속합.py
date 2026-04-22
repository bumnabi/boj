def Sieve(N):
    check=[True]*(N+1)
    check[:2]=False,False

    for i in range(2,N+1):
        if check[i]:
            for j in range(2*i,N+1,i):
                check[j]=False

    return [i for i in range(2,N+1) if check[i]]

N=int(input())
pn=Sieve(N)

ans=sum=l=r=0
while r<len(pn):
    sum+=pn[r]
    r+=1

    while sum>N:
        sum-=pn[l]
        l+=1
    
    if sum==N:
        ans+=1

print(ans)