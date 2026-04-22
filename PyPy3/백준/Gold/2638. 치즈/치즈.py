def dfs(y,x):
    if arr[y][x]!='0': return 
    arr[y][x]='x'
    for i in range(4):
        ny,nx = y+dy[i],x+dx[i]
        if 0<=ny<H and 0<=nx<W and arr[ny][nx]=='0':
            dfs(ny,nx)

def find_C_and_remove():
    rtn=False 
    for y in range(H):
        for x in range(W):
            if arr[y][x]=='C':
                arr[y][x]='x'
                rtn=True
    return rtn

def marking_C():
    rtn=False
    for y in range(H):
        for x in range(W):
            if arr[y][x]=='1':
                cnt=0
                for i in range(4):
                    ny,nx = y+dy[i],x+dx[i]
                    if 0<=ny<H and 0<=nx<W and arr[ny][nx]=='x':
                        cnt+=1
                if cnt >=2: 
                    arr[y][x]='C'
                    rtn=True 
    return rtn

def inner_air_update_as_x():
    for y in range(H):
        for x in range(W):
            if arr[y][x]=='x':
                for i in range(4):
                    ny,nx = y+dy[i],x+dx[i]
                    if 0<=ny<H and 0<=nx<W and arr[ny][nx]=='0':
                        dfs(ny,nx)
                    

#input & init
H,W=map(int,input().split())
arr=[input().split() for _ in range(H)]
dy,dx=[-1,1,0,0],[0,0,-1,1]
ans=0

#외부 공기를 x로 변경
dfs(0,0)

#공기와 두변이 접하는 부분을 C로 마킹
while marking_C():
    #C 표시를 찾고 제거 
    find_C_and_remove()
    ans+=1
    #외기와 접하게 된 내기를 x로 업데이트
    inner_air_update_as_x()

print(ans)