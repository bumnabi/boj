import sys
import heapq as Q
input=sys.stdin.readline
n,m=input().split()
arr=list(map(int,input().split()))

Q.heapify(arr)
for i in range(int(m)):
  a=Q.heappop(arr)
  b=Q.heappop(arr)
  Q.heappush(arr, a+b)
  Q.heappush(arr, a+b)

print(sum(arr))