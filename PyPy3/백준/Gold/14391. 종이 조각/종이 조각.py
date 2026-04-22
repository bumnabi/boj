n,m=map(int,input().split())
arr=[]
for _ in range(n):
    arr.append(list(map(int,list(input()))))

# print(arr)

def calc(data,y,x,visited):
    # print(data,j,k,visited)
    
    rtn=0
    if data[y][x]:#1일때 가로방향
        for row in range(x,m):
            if data[y][row]==0: break
            visited[y][row]=True 
            rtn = rtn*10 + arr[y][row]
    else: #0일때 세로 방향
        for row in range(y,n):
            if data[row][x]==1: break
            visited[row][x]=True 
            rtn = rtn*10 + arr[row][x]
    return rtn 

answer=0
for i in range(0,2**(n*m)):
    b=f'{bin(i)[2:]:>0{n*m}}'
    # print(i,b,len(b))
    data=[]
    for j in range(n):
        data.append(list(map(int,list(b[j*m:j*m+m]))))
    #print(i, *data,sep='\n')

    visited=[[False]*m for _ in range(n)]

    temp=0
    for j in range(n):
        for k in range(m):
            if not visited[j][k]:
                temp+=calc(data,j,k,visited)

    answer=max(temp,answer)

print(answer)