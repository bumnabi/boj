def find_coin():
    rtn=[]
    i=0
    for y in range(H):
        for x in range(W):
            if tbl[y][x]=='o':
                rtn.append(y)
                rtn.append(x)
    return rtn

def isnok(y,x):
    return not (0<=y<H and 0<=x<W)

def isok(y,x):
    return (0<=y<H and 0<=x<W)

def move(y,x,ny,nx):
    #ny,nx 좌표로 이동하지 못하는 경우 
    if isok(ny,nx) and tbl[ny][nx]=='#': 
        return (y,x)
    else: #next 좌표로 이동하는 경우 
        return (ny,nx)

def dfs(y1,x1,y2,x2,cnt):
    global ans
    if cnt>=ans or cnt>10: return
    if (y1,x1,y2,x2) in visited and visited[(y1,x1,y2,x2)] <= cnt: 
        return
    visited[(y1,x1,y2,x2)]=cnt

    for dy,dx in zip([-1,1,0,0],[0,0,-1,1]):
        ny1,nx1=y1+dy,x1+dx
        ny2,nx2=y2+dy,x2+dx

        ny1,nx1=move(y1,x1,ny1,nx1)
        ny2,nx2=move(y2,x2,ny2,nx2)

        if isnok(ny1,nx1) and isnok(ny2,nx2):
            continue
        elif isnok(ny1,nx1) or isnok(ny2,nx2):
            ans=min(ans,cnt+1)
            continue

        dfs(ny1,nx1,ny2,nx2,cnt+1)

H,W=map(int,input().split())
tbl=[list(input()) for _ in range(H)]
y1,x1,y2,x2=find_coin()

ans=10**9
visited={}
dfs(y1,x1,y2,x2,0)
print(ans if ans<=10 else -1)