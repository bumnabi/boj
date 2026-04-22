#input & init 
arr=[]
N=int(input())
for i in range(N):
    arr.append(list(map(int,input().split())))

INF=float('inf')
R,G,B=0,1,2
ans=INF
#시작 위치를 R,G,B 경우로 3번 탐색한다.
for color in [R,G,B]:
    other_color1=(color+1)%3
    other_color2=(color+2)%3
    dp=[ [0]*3 for _ in range(N)]
    #시작 color가 아닌 두 컬러는 INF
    dp[0][color] = arr[0][color]
    dp[0][other_color1] = INF
    dp[0][other_color2] = INF

    for i in range(1,N):    
        dp[i][R]= arr[i][R] + min(dp[i-1][G],dp[i-1][B])
        dp[i][G]= arr[i][G] + min(dp[i-1][R],dp[i-1][B])
        dp[i][B]= arr[i][B] + min(dp[i-1][R],dp[i-1][G])

    #시작 color가 아닌 두 컬러 최종 값중 최소 값을 취소한
    #규칙에서 첫번째 시작 컬러와 마지막 컬러는 달라야 한다.
    ans=min(ans,dp[-1][other_color1],dp[-1][other_color2])

print(ans)