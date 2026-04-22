from heapq import heappop as hpop, heappush as hpush

N=int(input())
hwork=[list(map(int,input().split())) for _ in range(N)]
hwork.sort()

heap=[]
for d,c in hwork:
    hpush(heap,c)

    if len(heap) > d:
        hpop(heap)
print(sum(heap))