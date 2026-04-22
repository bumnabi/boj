from collections import deque 

def bfs(y,x):
    ans=0
    que=deque()
    que.append( (y,x) )
    arr[y][x]='v'

    while que:
        y,x=que.popleft()
        #print('>>',y,x,ans)

        for dy,dx in [(-1,0),(1,0),(0,-1),(0,1)]:
            ny=y+dy 
            nx=x+dx

            if 0<=ny<h and 0<=nx<w:
                if arr[ny][nx] in 'OP':
                    que.append( (ny,nx) )

                    if arr[ny][nx]=='P': ans+=1
                    arr[ny][nx]='v'

    if ans:
        print(ans)
    else:
        print('TT')

h,w=map(int,input().split())
arr=[]
i_y=i_x=-1
for y in range(h):
    arr.append(list(input()))
    if 'I' in arr[y]:
        i_x=arr[y].index('I')
        i_y=y

#print(arr,i_y,i_x)
bfs(i_y,i_x)
