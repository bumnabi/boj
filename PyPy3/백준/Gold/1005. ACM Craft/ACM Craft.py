import sys 
from collections import deque 
input=sys.stdin.readline

t=int(input().strip())

for i_ in range(t):
    n,k=map(int,input().strip().split())
    times=[0]+list(map(int,input().strip().split()))
    #각 노드에 [연결되는 자식노드들], [각 부모 노드들 통해서 소요된 시간들]
    arr = [ [[],[]] for _ in range(n+1)]
    degree = [0]*(n+1)

    for _ in range(k):
        a,b = map(int, input().split())

        arr[a][0].append(b)
        degree[b]+=1 

    target = int(input().strip())
    def sort(target):
        que=deque()
        ans=[]
        for i in range(1,n+1):
            if degree[i]==0:
                que.append(i)
                arr[i][1].append(times[i])

        while que:
            pop=que.popleft()
            ans.append(pop)

            for j in arr[pop][0]:
                degree[j]-=1 

                arr[j][1].append( max(arr[pop][1])+times[j])
                if degree[j]==0:
                    que.append(j)

        #print(*ans)
        print(max(arr[target][1]))
    sort(target)