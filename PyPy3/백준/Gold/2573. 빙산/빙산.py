from collections import deque
def dfs(y,x,TBL):
    Q = deque() 
    Q.append((y,x))

    while Q:
        y,x=Q.popleft()

        for i in range(4):
            ny,nx = y+dy[i], x+dx[i]
            if TBL[ny][nx]!=0 and not visited[ny][nx]:
                visited[ny][nx]=True
                Q.append((ny,nx))

def cnt_dfs(TBL):
    cnt=0
    for y in range(1,H-1):
        for x in range(1,W-1):
            if TBL[y][x] != 0 and not visited[y][x]:
                visited[y][x]=True
                # print(y,x)
                dfs(y,x,TBL)
                cnt+=1
    return cnt

H,W=map(int,input().split())
arr=[list(map(int,input().split())) for _ in range(H)]
arr2=[[0]*W for _ in range(H)]

visited=[ [False]*W for _ in range(H) ]
dy,dx=[-1,1,0,0],[0,0,-1,1]
# print('>',cnt_dfs(arr))
if cnt_dfs(arr) >=2: 
    print(0)
    exit()

answer=0
tbl1,tbl2=arr,arr2
visited=[ [False]*W for _ in range(H) ]
while True:
    sum1=0
    answer+=1

    for y in range(1,H-1):
        for x in range(1,W-1):
            cnt=0
            if tbl1[y][x]==0: 
                tbl2[y][x]=0
                continue
            for i in range(4):
                ny,nx = y+dy[i], x+dx[i]
                if tbl1[ny][nx] == 0:
                    cnt+=1
            tbl2[y][x]=max(0,tbl1[y][x]-cnt)
            sum1+=tbl2[y][x]
    if sum1==0:
        answer=0
        break

    if cnt_dfs(tbl2)>=2: break 
    for y in range(1,H-1):
        for x in range(1,W-1):
            visited[y][x]=False

    tbl1,tbl2=tbl2,tbl1

print(answer)