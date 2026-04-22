def dfs(dot,start_y,start_x,y,x,depth):
    dy=[1,-1,0,0]
    dx=[0,0,-1,1]

    for i in range(4):
        ny=dy[i]+y
        nx=dx[i]+x 

        if 0<=ny<n and 0<=nx<m and arr[ny][nx]==dot:
            if start_y==ny and start_x==nx and depth+1>=4:
                return True 
            
            if not visited[ny][nx]:
                visited[ny][nx]=True
                if dfs(arr[ny][nx],start_y,start_x,ny,nx,depth+1): return True 

    return False

n,m=map(int,input().split())
arr=[]
for _ in range(n):
    arr.append(list(input()))

for y in range(n):
    for x in range(m):
        visited=[[False]*m for _ in range(n)]
        visited[y][x]=True
        if dfs(arr[y][x],y,x,y,x,0):
            print('Yes')
            exit() 
else:
    print('No')