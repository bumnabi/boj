N=int(input())
arr=[list(map(int,input().split())) for _ in range(N)]

def check(y,x,w):
    v=arr[y][x]
    for i in range(w):
        for j in range(w):
            if arr[y+i][x+j]!=v: 
                return False
    return True

ans = {-1:0,0:0,1:0}
def solve(y,x,w):
    rtn=check(y,x,w)

    if rtn:
        v=arr[y][x]
        ans[v]+=1
        return
    else:
        nw=w//3
        for i in range(3):
            for j in range(3):
                solve(y+nw*i,x+nw*j,nw)

solve(0,0,N)
print(*ans.values(),sep='\n')