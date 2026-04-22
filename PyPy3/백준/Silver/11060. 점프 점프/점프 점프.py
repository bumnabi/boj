#input 
N=int(input())
arr=list(map(int,input().split()))
#-1로 초기화 하고, 첫번째 칸은 0번
dp=[-1]*N
dp[0]=0

#각 칸의 데이타를 바탕으로 dp 테이블을 업데이트 한다. 
for i in range(N):
    #현재 칸에 도착할 수 없다면, 점프를 할수도 없으므로 무시 
    if dp[i]==-1: continue
    #현재 칸에서 도착할 수 있는 모든 칸에 대해서 업데이트 한다. 
    for j in range(i+1,i+1+arr[i]):
        #유효하지 않은 값이면 종료 
        if j>=N: break
        #첫번째 업데이트이면 dp[i]값 + 1 : i 번째 자리에서 한번더 점프하기 때문
        if dp[j]==-1:
            dp[j]=dp[i]+1
        else: # 기존 dp값과 이번 점프 회수를 비교하여 더 작은값이면 업데이트 한다
            dp[j]=min(dp[i]+1, dp[j])
#정답 출력
print(dp[-1])