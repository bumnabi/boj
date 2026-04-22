def mii():
    return map(int,input().split())
N,M=mii()

item=[]

for _ in range(N):
    v,c,k=mii()
    cnt=1
    while k>0:
        if k-cnt>=0:
            n=cnt
            k-=cnt
        else:
            n=k
            k=0
        item.append((n*v,n*c))
        cnt*=2
dp= [0]*(M+1)
for v,c in item:
    for j in range(M,v-1,-1):
        dp[j]=max(dp[j-v]+c, dp[j])
print(max(dp))