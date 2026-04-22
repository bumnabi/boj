def dfs(y,x,dist,is_first=False):
    if not is_first and y==guard_y and x==guard_x:
        return True

    if (y,x) in coord:
        coord[(y,x)]=min(dist,coord[(y,x)])

    for i in range(4):
        ny=dy[i]+y
        nx=dx[i]+x

        if 0<=ny<MAX and 0<=nx<MAX:
            if not visited[ny][nx] and arr[ny][nx]:
                visited[ny][nx]=True
                return dfs(ny,nx,dist+1)

    return False 

def rect(w,h):
    for x in range(w+1):
        arr[0][x]=1
    for y in range(1,h):
        for x in (0,w):
            arr[y][x]=1
    for x in range(w+1):
        arr[h][x]=1

def get_yx(news,dist):
    if news==1: y,x=0,dist
    elif news==2: y,x=H,dist
    elif news==3: y,x=dist,0
    else: y,x=dist,W

    return (y,x)
### ###
dy=[-1,1,0,0]
dx=[0,0,-1,1]
MAX=101
arr=[ [0]*MAX for _ in range(MAX)]
coord={}

W,H=map(int,input().split())

for _ in range(int(input())):
    news,dist=map(int,input().split())
    coord[get_yx(news,dist)]=1000

guard_news,guard_dist=map(int,input().split())
guard_y,guard_x=get_yx(guard_news,guard_dist)
rect(W,H)

if guard_news in [1,2]:
    for y1,x1 in [(0,-1),(0,1)]:
        visited=[ [False]*MAX for _ in range(MAX)]
        visited[guard_y+y1][guard_x+x1]=True
        visited[guard_y][guard_x]=True
        dfs(guard_y+y1,guard_x+x1,1,is_first=True)
else:
    for y1,x1 in [(-1,0),(1,0)]:
        visited=[ [False]*MAX for _ in range(MAX)]
        visited[guard_y+y1][guard_x+x1]=True
        visited[guard_y][guard_x]=True
        dfs(guard_y+y1,guard_x+x1,1,is_first=True)

print(sum(coord.values()))