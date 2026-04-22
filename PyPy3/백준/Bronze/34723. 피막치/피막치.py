P,M,C=map(int,input().split())
X=int(input())

ans=10**10
for p in range(1,P+1):
    for m in range(1,M+1):
        for c in range(1,C+1):
            ans=min(ans,abs((p+m)*(m+c)-X))
print(ans)