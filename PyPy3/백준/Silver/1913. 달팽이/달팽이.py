N=int(input())
T=int(input())

arr=[[0]*N for _ in range(N)]
move=[]
for i in range(1,N):
  move.append(i)
  move.append(i)
move.append(N-1)

y,x=N//2,N//2
arr[y][x]=1
if T==1: ans=(y+1,x+1)

dy,dx=[-1,0,1,0],[0,1,0,-1]
i,n=0,2
for cnt in move:
  for _ in range(cnt):
    y+=dy[i]
    x+=dx[i]
    arr[y][x]=n
    if T==n: ans=(y+1,x+1)
    n+=1
  i+=1
  i%=4

for r in arr:  
  print(*r)
print(*ans)