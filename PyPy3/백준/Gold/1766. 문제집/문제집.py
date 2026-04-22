import sys 
from collections import deque 
input=sys.stdin.readline

n,k=map(int,input().strip().split())
arr = [ [] for _ in range(n+1)]
degree = [0]*(n+1)

for i_ in range(k):
    a,b=map(int,input().strip().split())

    arr[a].append(b)
    degree[b]+=1 


#print( degree,arr)
que = deque()

for i in range(1,n+1):
    if degree[i]==0:
        que.append(i)
        degree[i]=-1
        break 

ans = []
last_i=0
while que:
    p=que.popleft()
    ans.append(p)
    for i in arr[p]:
        degree[i]-=1 

    for i in range(1, n+1):
        if degree[i]==0:
            que.append(i)
            degree[i]=-1
            break

#print(degree)
print(*ans)        
