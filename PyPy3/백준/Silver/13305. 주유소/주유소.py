N=int(input())
dist=list(map(int,input().split()))
cost=list(map(int,input().split()))

min_cost=10**12
answer=0
for i in range(len(dist)):
    if cost[i] < min_cost:
        min_cost=cost[i]
    answer+= min_cost*dist[i]

print(answer)