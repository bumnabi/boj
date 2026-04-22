N=int(input())
arr=list(map(int,input().split()))

# 0 row : 값을 제거하지 않은 경우 
# 1 row : 값을 제거한 경우
dp=[ [0]*N for _ in range(2)]

dp[0][0]=arr[0]

if N==1:
    print(arr[0])
else:
    ans=-float('INF')
    for i in range(1,N):
        # 제거하는 값이 없는 경우
        # (이전까지의 연속합 + i번쨰 원소) 와 (i번째 원소)를 비교하여 큰 경우를 대입
        dp[0][i]=max(dp[0][i-1]+arr[i],arr[i])
        # 특정 원소를 제거하는 경우 
        # 1. i번째 원소를 제거하는 경우 
        # 2. i번째 이전에서 이미 특정 원소를 제거하여 i번째 원소를 선택하는 경우  
        dp[1][i]=max(dp[0][i-1], dp[1][i-1]+arr[i])
        ans=max(dp[0][i], dp[1][i],ans)
    print(ans)