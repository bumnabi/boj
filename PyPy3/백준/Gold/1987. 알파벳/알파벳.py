#dfs 탐색
def dfs(y,x,depth):
    global ans
    dx=[0,0,-1,1]
    dy=[-1,1,0,0]

    ans=max(ans,depth)

    for i in range(4):
        ny,nx=dy[i]+y,dx[i]+x 
        #좌표가 유효하고 사용되지 않았으면
        if 0<=ny<H and 0<=nx<W and check[ord(arr[ny][nx])-65]==0:
            #사용됨으로 표시하고 호출
            check[ord(arr[ny][nx])-65]=1
            dfs(ny,nx,depth+1)
            check[ord(arr[ny][nx])-65]=0

#입력 및 전역변수 초기화 
H,W=map(int,input().split())
arr=[input() for _ in range(H)]

#해당 알파벳이 사용되었는지 체크하기 위함 
#(기존 dfs 구현의 in 연산자를 대체하고 패스됨. in 연산자가 시간이 많이 걸리는 구나)
check=[0]*26
ans=0
check[ord(arr[0][0])-65]=1
dfs(0,0,1)
print(ans)