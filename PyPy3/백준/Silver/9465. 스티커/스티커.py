for _ in range(int(input())):
    n=int(input())
    arr=[]

    arr.append(list(map(int,input().split())))
    arr.append(list(map(int,input().split())))
    
    dp = [ [0]*(n+1) for _ in range(2) ]

    dp[0][1]=arr[0][0]
    dp[1][1]=arr[1][0]

    #zigzag로 연속해서 더하거나, 하나 건너 띄어서 더하는것중 더 큰 값을 저장
    for i in range(1,n):
        dp[0][i+1] = max( dp[1][i] + arr[0][i], dp[1][i-1]+arr[0][i])
        dp[1][i+1] = max( dp[0][i] + arr[1][i], dp[0][i-1]+arr[1][i])

    print(max(max(dp[0]),max(dp[1])))