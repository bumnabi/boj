def draw(n,y,x):
    if n<=0: return
    if n%2:#odd ↙ → ↖
        dy,dx=[1,0,-1],[-1,1,-1]
        ny,nx=y+sero[n]-2,x
    else:  #even ↗ ← ↘
        dy,dx=[-1,0,1],[1,-1,1]
        ny,nx=y-sero[n]+2,x

    arr[y][x]='*'
    cnt=[ sero[n]-1,garo[n]-1,sero[n]-2]
    for i in range(3):
        for j in range(cnt[i]):
            y,x=y+dy[i], x+dx[i]
            arr[y][x]='*'

    draw(n-1,ny,nx)

if __name__=='__main__':
    sero=[0,1]
    garo=[0,1]
    for _ in range(9):
        sero.append(sero[-1]*2+1)
        garo.append(sero[-1]*2-1)

    n=int(input())
    W,H=garo[n],sero[n]
    arr=[[' ']*W for _ in range(H)]

    if n%2: #odd
        draw(n,0,W//2)
    else:   #even             
        draw(n,H-1,W//2)  

    for row in arr:
        print("".join(row).rstrip())