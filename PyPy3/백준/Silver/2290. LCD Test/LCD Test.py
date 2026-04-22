num=[[1,1,1,0,1,1,1],[0,0,1,0,0,1,0],[1,0,1,1,1,0,1],
     [1,0,1,1,0,1,1],[0,1,1,1,0,1,0],[1,1,0,1,0,1,1],
     [1,1,0,1,1,1,1],[1,0,1,0,0,1,0],[1,1,1,1,1,1,1],[1,1,1,1,0,1,1]]

def draw(arr,y,x,s_seg,d):
    dy=[0,1,1,1+d,2+d,2+d,2+2*d]
    dx=[1,0,1+d,1,0,1+d,1]

    char='-||-||-'
    for i in range(7):
        for j in range(d):
            if i in [0,3,6]:
                ny=y+dy[i]
                nx=x+dx[i]+j
            else:
                ny=y+dy[i]+j
                nx=x+dx[i]

            if s_seg[i]:
                arr[ny][nx]=char[i]

s,n=input().split()
s=int(s)
arr=[ [' ']*(s+2+1)*len(n) for _ in range(2*s+3)]

for i,v in enumerate(n):
    v=int(v)
    draw(arr,0,(s+2)*i+i,num[v],s)

for row in arr:
    print(*row,sep='')