N=int(input())

W=1+ 4*(N-1)
arr=[[' ']*W for _ in range(W)]
y_base,x_base=0,0
dy,dx = [0,1,0,-1],[1,0,-1,0]
for i in range(N-1,-1,-1):
    idx=0
    W=4*i if i!=0 else 1
    y,x=y_base,x_base
    for idx in range(4):
        if W==1: 
            arr[y][x]='*'
            break
        for j in range(W):
            y,x=y+dy[idx],x+dx[idx]
            arr[y][x]='*'
    y_base+=2
    x_base+=2

for row in arr:
    print(''.join(row).rstrip())