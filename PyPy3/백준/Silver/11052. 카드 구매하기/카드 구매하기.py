n=int(input())
arr=[0]+list(map(int,input().split()))
dp=[0]*(n+1)

for i in range(1,n+1):
    temp=arr[i]
    for j in range(1,i//2+1):
        temp=max(dp[j] + dp[i-j],temp)
    dp[i]=temp
print(dp[n])