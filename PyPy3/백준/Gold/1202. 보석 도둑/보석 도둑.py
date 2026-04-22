import sys
import heapq

R=sys.stdin.readline

N,K=map(int,input().split())
jewel=[tuple(map(int,R().split())) for _ in range(N)]
bag=[int(R().strip()) for _ in range(K)]

jewel.sort(reverse=True)
bag.sort(reverse=True)

candidate=[]

ans=0
while bag:
    cur_bag=bag.pop()

    while jewel:
        j_w,j_v=jewel.pop()

        if cur_bag >= j_w:
            heapq.heappush(candidate,-j_v)
        else:
            jewel.append((j_w,j_v))
            break
    if candidate:
        ans-=heapq.heappop(candidate)

print(ans)