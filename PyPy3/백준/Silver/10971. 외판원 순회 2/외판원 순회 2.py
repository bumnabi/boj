import itertools
N = int(input())
cost=[]
for i in range(N):
    cost.append(list(map(int,input().split())))

#모든 경우의 수를 만들고, 해당 경로의 cost를 계산한다. 
per = itertools.permutations(list(range(N)),N)
answer = 10000000
for p in per:
    tmp = 0
    for i, v in enumerate(p,-1):
        #중간에 경로가 끊기거나, 기존 최소비용을 초과하면 중단한다.
        if(cost[p[i]][v] == 0 or answer <= tmp):
            break
        tmp += cost[p[i]][v]
    else:
        answer = min(tmp,answer)
print(answer)