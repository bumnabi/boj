from collections import deque

def bfs(y,x,target,v):
    
    v[y][x]=True

    Q=deque([(y,x,1)])
    path=[(y,x)]

    dy,dx=[-1,1,0,0],[0,0,-1,1]
    cnt=1
    while Q:
        y,x,d=Q.popleft()

        for i in range(4):
            ny,nx=y+dy[i],x+dx[i]
            if 0<=ny<12 and 0<=nx<6 and not v[ny][nx] and arr[ny][nx]==target:
                v[ny][nx]=True
                cnt+=1
                Q.append((ny,nx,cnt))
                path.append((ny,nx))

    if len(path)>=4:
        for y1,x1 in path:
            arr[y1][x1]='.'
        return True

    return False

arr=[list(input()) for _ in range(12)]

ans=0
not_pang_cnt=0
while True:
    ispang=False
    v=[ [False]*6 for _ in range(12)]
    for y in range(12):
        for x in range(6):
            if arr[y][x]!='.' and not v[y][x]:
                ispang |= bfs(y,x,arr[y][x],v)

    if ispang: 
        ans+=1
        not_pang_cnt=0
    else:
        not_pang_cnt+=1

    for y in range(10,-1,-1):
        for x in range(6):
            for y1 in range(11,y,-1):
                if arr[y1][x]=='.' and arr[y][x]!='.':
                    arr[y1][x],arr[y][x]=arr[y][x],'.'
                    break

    if not_pang_cnt==2:
        break
print(ans)