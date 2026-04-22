from collections import  deque

def bfs(arr):
    que=deque()

    #add init tomato
    for z in range(height):
        for y in range(row):
            for x in range(col):
                if arr[z][y][x]==1:
                    que.append((z,y,x))

    dz=[1,-1,0,0,0,0]
    dy=[0,0,1,-1,0,0]
    dx=[0,0,0,0,-1,1]
    #bfs search
    while que:
        z,y,x=que.popleft()
        for i in range(6):
            n_z,n_y,n_x=dz[i]+z,dy[i]+y,dx[i]+x  
            if 0<=n_z<height and 0<=n_y<row and 0<=n_x<col:
                if arr[n_z][n_y][n_x]==0:
                    que.append((n_z,n_y,n_x))
                    arr[n_z][n_y][n_x]=arr[z][y][x]+1

    ans=-1
    #return ans
    for z in range(height):
        for y in range(row):
                if 0 in arr[z][y]:
                    return -1 
                ans = max(ans,max(arr[z][y]))

    return ans-1

###########################################################
arr=[]
#input & init arr
col,row,height=map(int,input().split())
for z in range(height):
    new_layer=[]
    for y in range(row):
        new_layer.append(list(map(int,input().split())))

    arr.append(new_layer)

#search
print(bfs(arr))