from heapq import heappop as hpop, heappush as hpush

N=int(input())
l=[list(map(int,input().split())) for _ in range(N)]
l.sort()

mroom=[]
for s,e in l:
    if mroom and mroom[0]<=s:
        hpop(mroom)
    hpush(mroom,e)

print(len(mroom))