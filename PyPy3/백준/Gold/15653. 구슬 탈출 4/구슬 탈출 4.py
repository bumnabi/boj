import copy

def move(i,y,x,ch,tbl):
    #top up,bottom up ,left up,right up
    dy,dx=[1,-1,0,0],[0,0,1,-1]

    ori_y,ori_x=y,x
    while True:
        ny,nx=y+dy[i],x+dx[i]
        if tbl[ny][nx] == '.':
            y,x=ny,nx
        elif tbl[ny][nx]=='O':
            y,x=ny,nx
            break
        elif tbl[ny][nx] in '#BR':
            break

    tbl[ori_y][ori_x]='.'
    if tbl[y][x]!='O':tbl[y][x]=ch
    return (y,x)

#bfs 탐색 수행 (호출깊이, red좌표,blue좌표,현재tbl,호출경로)
def dfs(depth,r_y,r_x,b_y,b_x,tbl,path):
    global answer,ans_path
    # print('dfs:',depth,(r_y,r_x),(b_y,b_x),path)
    # RED가 출구 좌표에 도착이면
    if r_y == exit_y and r_x == exit_x:
        if DEBUG: print('success:',path)
        if answer>depth:
            answer,ans_path=depth,path
        return 1
    elif depth>answer:
        return 0
    
    #방문정보 등록
    visited[(r_y,r_x,b_y,b_x)]=len(path)

    #4방향 탐색 : top up,bottom up, left up, right up
    for i in range(4):
        #현재 tbl을 deepcopy
        tbl_copy=copy.deepcopy(tbl)
        #blue,red공의 현재 위치와 기울이는 방향에 따라 우선 순위가 있다
        #파란색을 먼저 움직여야 하는 경우
        if (i==0 and b_y > r_y) or (i==1 and b_y < r_y) or \
            (i==2 and b_x > r_x) or (i==3 and b_x < r_x):
                nb_y,nb_x=move(i,b_y,b_x,'B',tbl_copy)
                nr_y,nr_x=move(i,r_y,r_x,'R',tbl_copy)
        else: #빨간색을 먼저 움직여야 하는 경우
                nr_y,nr_x=move(i,r_y,r_x,'R',tbl_copy)   
                nb_y,nb_x=move(i,b_y,b_x,'B',tbl_copy)

        #blue가 탈출하면 contine
        if nb_y==exit_y and nb_x==exit_x: continue

        #기존에 방문한적이 없거나 이동 횟수가 적으면 dfs 탐색
        if (nr_y,nr_x,nb_y,nb_x) not in visited or visited[(nr_y,nr_x,nb_y,nb_x)] > len(path)+1:
            dfs(depth+1, nr_y,nr_x,nb_y,nb_x,tbl_copy,path+dir[i])

    return 0
if __name__=='__main__':
    H,W=map(int,input().split())
    arr=[list(input()) for _ in range(H)]
    DEBUG=False
    dir='DURL'

    for y in range(H):
        for x in range(W):
            if arr[y][x]=='O': exit_y,exit_x=y,x
            if arr[y][x]=='R': red_y,red_x=y,x
            if arr[y][x]=='B': blue_y,blue_x=y,x
    answer=100
    ans_path=''
    visited={}

    dfs(0,red_y,red_x,blue_y,blue_x,arr,'')
    
    print(answer if answer!=100 else -1)
    #print(ans_path)