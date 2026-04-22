N,M=map(int,input().split())

obstacle = {}

for _ in range(N):
    x,y=map(int,input().split())
    obstacle[(x,y)]=True 
cmd=input()
x,y=0,0
for c in cmd:
    nx,ny=x,y
    if c=='L':
        nx-=1
    elif c=='R':
        nx+=1
    elif c=='U':
        ny+=1
    else:
        ny-=1 
    
    if (nx,ny) not in obstacle: x,y=nx,ny

print(x,y)