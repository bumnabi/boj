N,M,K=map(int,input().split())
cost=list(map(int,input().split()))

dp={K:0}

for c in cost:
    new_dp={}
    for k, v in dp.items():
        #cost c물건을 수리한 경우,마법력은 c만큼 감소하고
        #수익은 max(dp.get(k-c, 0), v+c) : 기존값이나 물건을 수리했을 때의 수익 중 큰 값으로 갱신
        if k-c>=0:
            new_dp[k-c]=max(new_dp.get(k-c, 0), v+c)

        #수리하지 않고 명상한 경우, M만큼 마법력 증가
        new_dp[k+M]=max(new_dp.get(k+M, 0), v)

    dp=new_dp

print(max(dp.values()))