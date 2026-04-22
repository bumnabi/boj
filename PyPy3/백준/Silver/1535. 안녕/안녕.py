N=int(input())
L=list(map(int,input().split()))
J=list(map(int,input().split()))
dp=[0]*100
for k in range(N):
    l,j=L[k],J[k] #L:체력,J:기쁨
    for i in range(99,-1,-1):
        if i-l>=0:
            dp[i]=max(dp[i],dp[i-l]+j)

print(dp[-1])