def solve(T,c,n,d,q):
  cnt=[c,n,d,q]
  unit=[1,5,10,25]
  #coin별 개수 및 조합이 완성되었는지를 저장[4]
  dp=[[0,0,0,0,0] for _ in range(T+1)]
  dp[0][4]=1
  
  #dp table을 업데이트
  for i,c in enumerate(unit):
    for t in range(1,T+1):
      #t-c이 유효하고 조합이 완성되었고, 코인 여유가 있으면
      if t-c>=0 and dp[t-c][4] and dp[t-c][i]<cnt[i]:
        coin=dp[t-c][:]
        coin[i]+=1
        #coin[]을 업데이트하고,기존보다 개수가 많은지 확인하고
        #dp를 업데이트 한다
        if sum(coin) > sum(dp[t]):
          dp[t]=coin
  #마지막 항목에서 [4] 값을 뺀 나머지 return
  return dp[-1][:-1]

T,c,n,d,q=map(int,input().split())
print(*solve(T,c,n,d,q))