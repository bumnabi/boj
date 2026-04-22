
n=int(input())
m=int(input())
INF=float('inf')
arr=[[INF]*(n+1) for _ in range(n+1)]

for i in range(n + 1):
    arr[i][i] = 1

for i in range(1,n+1):
    row=list(map(int,input().split()))

    for j,v in enumerate(row):
        if v!=0:
            arr[i][j+1]=v

# print(arr,sep='\n')
cities=list(map(int,input().split()))
for k in range(1,n+1):
    for i in range(1,n+1):
        for j in range(1,n+1):
            arr[i][j]=min(arr[i][j],arr[i][k]+arr[k][j])

ans=True 
for k in range(len(cities)-1):
    i,j=cities[k],cities[k+1]
    if arr[i][j]==INF or arr[i][j]==0:
        ans=False
        break

print('YES' if ans else 'NO')