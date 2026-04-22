N,K,C=map(int,input().split())
l=list(map(int,input().split()))
l.sort()
j=0
bag=0
ans=sum(l[:K])
first=True
for i in range(1,C+1):
    if N-j>K:
        while bag+l[j]<=i:
            bag+=l[j]
            ans-=l[j]
            if j+K<N: 
                ans+=l[j+K]
                j+=1
            else: 
                break
    else:
        if first:
            first=False
            ans=sum(l[-K:])
    print(ans)