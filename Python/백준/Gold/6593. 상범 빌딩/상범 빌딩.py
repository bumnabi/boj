from collections import deque
def bfs(start,end):
    z,y,x=start
    q=deque()
    q.append(start+[0])

    while q:
        z,y,x,t=q.popleft()
        if [z,y,x]==end:
            return t
        for dz,dy,dx in [(0,-1,0),(0,1,0),(0,0,-1),(0,0,1),(1,0,0),(-1,0,0)]:
            nz,ny,nx=z+dz,y+dy,x+dx

            if 0<=nz<Z and 0<=ny<H and 0<=nx<W:
                if arr[nz][ny][nx] in '.E':
                    arr[nz][ny][nx]='#'
                    q.append([nz,ny,nx,t+1])

    return -1

while True:
    Z,H,W=map(int,input().split())
    if Z+H+W==0: break

    arr=[]
    for z in range(Z):
        floor=[]
        for y in range(H):
            s=input()
            if 'S' in s:
                x=s.index('S')
                start=[z,y,x]
            elif 'E' in s:
                x=s.index('E')
                end=[z,y,x]
            floor.append(list(s))
        arr.append(floor)
        input()
    
    v=bfs(start,end)
    if v==-1:
        print('Trapped!')
    else:
        print(f'Escaped in {v} minute(s).')