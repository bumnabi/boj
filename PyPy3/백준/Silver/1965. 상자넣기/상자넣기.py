N=int(input())
nums=list(map(int,input().split()))

dp=[1]*N
for i in range(1,N):
    x1=0
    for j in range(i):
        if nums[i] > nums[j] and x1 < dp[j]:  
            x1=dp[j]
    dp[i]=x1+1
print(max(dp))