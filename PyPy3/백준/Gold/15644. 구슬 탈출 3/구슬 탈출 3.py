import copy

def move(i,y,x,ch,tbl):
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

def dfs(depth,r_y,r_x,b_y,b_x,tbl,path):
    global answer,ans_path
    if r_y == exit_y and r_x == exit_x:
        if answer>depth:
            answer,ans_path=depth,path
        return 1
    elif depth>answer:
        return 0
    
    visited[(r_y,r_x,b_y,b_x)]=len(path)
    for i in range(4):
        tbl_copy=copy.deepcopy(tbl)
        if (i==0 and b_y > r_y) or (i==1 and b_y < r_y) or \
            (i==2 and b_x > r_x) or (i==3 and b_x < r_x):
                nb_y,nb_x=move(i,b_y,b_x,'B',tbl_copy)
                nr_y,nr_x=move(i,r_y,r_x,'R',tbl_copy)
        else:
                nr_y,nr_x=move(i,r_y,r_x,'R',tbl_copy)   
                nb_y,nb_x=move(i,b_y,b_x,'B',tbl_copy)

        if nb_y==exit_y and nb_x==exit_x: continue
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
    
    if answer>10:
        print(-1)
    else:
        print(answer)
        print(ans_path)