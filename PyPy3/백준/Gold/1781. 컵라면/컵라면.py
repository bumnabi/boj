from heapq import heappop as hpop, heappush as hpush

N=int(input())
problems=[list(map(int,input().split())) for _ in range(N)]
problems.sort()

ramyeon=[]
for d,c in problems:
    hpush(ramyeon,c)

    if len(ramyeon) > d:
        hpop(ramyeon)
print(sum(ramyeon))