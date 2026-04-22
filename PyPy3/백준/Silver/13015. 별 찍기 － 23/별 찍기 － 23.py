#12개 선을 각각 N에 따라 그린다 

def h_line(y,x):
    for i in range(N):
        arr[y][x+i]='*'

def d_line(y,x,idx):
    for i in range(N):
        arr[y+dy[idx]*i][x+dx[idx]*i]='*'

N=int(input())
W,H=N+(N-1)*3, 2*N-1

arr=[[' ']*W for _ in range(H)]
dy,dx=[1,1],[1,-1]

#윗 수평
h_line(0,0)
h_line(0,N+(N-1)*2-1)

#윗 대각선 (idx=0 ↘, idx=1 ↙)
d_line(0,0,0)
d_line(0,N-1,0)
d_line(0,N+(N-1)*2-1,1)
d_line(0,N+(N-1)*3-1,1)

#아래 대각선
d_line(N-1,N-1,1)
d_line(N-1,(N-1)*2,1)
d_line(N-1,(N-1)*2,0)
d_line(N-1,(N-1)*3,0)

#아래 수평
h_line(H-1,0)
h_line(H-1,N+(N-1)*2-1)

for y in range(H):
    print(''.join(arr[y]).rstrip(),sep='')