#heapq에서 작은값 2개를 얻어서 더하고 추가하는 과정을 계속 거친다.
#더한 값을 계속 누적하면 정답
import heapq

def sol(nums):
    ans=0
    heapq.heapify(nums)

    while len(nums)>1:
        a=heapq.heappop(nums)
        b=heapq.heappop(nums)
        ans+=(a+b)
        heapq.heappush(nums,a+b)
    print(ans)

N=int(input())
for _ in range(N):
    input()
    nums=list(map(int,input().split()))
    sol(nums)