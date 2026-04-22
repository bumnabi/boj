from itertools import combinations
N,M=map(int,input().split())
arr=[list(map(int,input().split())) for _ in range(N)]

home=[]
dak=[]
for y in range(N):
  for x in range(N):
    if arr[y][x]==1: home.append((y,x))
    if arr[y][x]==2: dak.append((y,x))

ans=10**10
for store in combinations(list(range(len(dak))),M):
  t=0
  for h in home:
    dist=10**10
    for i in store:
      dist=min(dist,abs(dak[i][0]-h[0])+abs(dak[i][1]-h[1]))
    t+=dist
  ans=min(ans,t)
print(ans)