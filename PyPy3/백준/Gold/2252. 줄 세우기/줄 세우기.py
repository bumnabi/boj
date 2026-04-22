import sys 
from collections import deque 
input=sys.stdin.readline

n,m=map(int,input().strip().split())
#각 노드에 연결되는 노드 정보를 가짐
arr = [ [] for _ in range(n+1)]
degree = [0]*(n+1)

for _ in range(m):
    a,b = map(int, input().split())

    arr[a].append(b)
    degree[b]+=1 

def sort():
    que=deque()
    ans=[]
    for i in range(1,n+1):
        if degree[i]==0:
            que.append(i)

    while que:
        pop=que.popleft()
        ans.append(pop)

        for j in arr[pop]:
            degree[j]-=1 

            if degree[j]==0:
                que.append(j)

    print(*ans)

sort()