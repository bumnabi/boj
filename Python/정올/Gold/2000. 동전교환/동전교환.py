#입력
N=int(input())
coin=list(map(int,input().split()))
target=int(input())

#dp 선언
dp=[float('inf')]*(target+1)
dp[0]=0

#dp 갱신
for i in range(N):
    c=coin[i]
    for j in range(target+1):
        if j-c>=0:
            dp[j]=min(dp[j-c]+1,dp[j])

#출력
if dp[target]==float('inf'):
    ans='impossible'
else:
    ans=dp[target]

print(ans)