n,m=map(int,input().split())
INF=float('inf')
graph=[[INF]*(n+1) for _ in range(n+1)]

for i in range(1,n+1):
    graph[i][i]=0

for _ in range(m):
    a,b=map(int,input().split())
    graph[a][b]=1
    graph[b][a]=1

#FloydWarshall()
for k in range(1,n+1):
    for i in range(1,n+1):
        for j in range(1,n+1):
            graph[i][j]=min(graph[i][j],graph[i][k]+graph[k][j])

#graph에서 가장 작은 연결지수가 작은 값을 구한다
ans=0
ans_min=INF
for i in range(1,n+1):
    s=sum(graph[i][1:])
    if ans_min > s:
        ans_min = s
        ans = i
print(ans)