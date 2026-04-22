#2234

from collections import deque
def bfs(y,x,id):
    Q=deque([(y,x)])
    visited[y][x]=id
    dy,dx=[1,0,-1,0],[0,1,0,-1] #하우상좌
    rtn=1

    while Q:
        y,x=Q.popleft()
        s=bin(arr[y][x])[2:]
        s=f'{int(s):04}'
        for i,v in enumerate(s):
            if v=='1': continue
            ny,nx=y+dy[i],x+dx[i]
            if not visited[ny][nx]: 
                Q.append((ny,nx))
                visited[ny][nx]=id
                rtn+=1
    
    return rtn

W,H=map(int,input().split())
arr=[list(map(int,input().split())) for _ in range(H)]

visited=[ [0]*W for _ in range(H) ]

id=1
room={}
for y in range(H):
    for x in range(W):
        if not visited[y][x]:
            cnt=bfs(y,x,id)
            room[id]=cnt
            id+=1
room_sum=0

for y in range(H-1):
    for x in range(W):
        if visited[y][x]!=visited[y+1][x]:
            r1=visited[y][x]
            r2=visited[y+1][x]
            room_sum=max(room_sum,room[r1]+room[r2])

for y in range(H):
    for x in range(W-1):
        if visited[y][x]!=visited[y][x+1]:
            r1=visited[y][x]
            r2=visited[y][x+1]
            room_sum=max(room_sum,room[r1]+room[r2])

print(len(room.keys()))
print(max(room.values()))
print(room_sum)