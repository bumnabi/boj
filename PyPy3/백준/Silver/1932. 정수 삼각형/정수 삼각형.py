n=int(input())
arr=[]

dp=[[] for _ in range(n)]
for i in range(n):
    arr.append(list(map(int,input().split())))

dp[0]= arr[0]
for i in range(1,n):
    for j in range(len(arr[i])):
        if j==0:
            dp[i].append(arr[i][j]+dp[i-1][0])
        elif j==(len(arr[i])-1):
            dp[i].append(arr[i][j]+dp[i-1][-1])
        else:
            case1=arr[i][j]+dp[i-1][j-1]
            case2=arr[i][j]+dp[i-1][j]
            dp[i].append(max(case1,case2))

print(max(dp[n-1]))