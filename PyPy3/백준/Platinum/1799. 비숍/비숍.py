
def solve(src):
    best=0
    def backtracking(i,cnt):
        nonlocal best
        if i>=len(src):
            best=max(best,cnt)
            return

        y,x=src[i]
        i_r,i_l=x+y,x-y
        # 선택 가능하면 선택
        if not used_r[i_r] and not used_l[i_l]:
            used_r[i_r]=used_l[i_l]=1
            backtracking(i+1, cnt+1 )
            used_r[i_r]=used_l[i_l]=0
        
        backtracking(i+1, cnt )
    backtracking(0,0)

    return best

N=int(input())
arr=[list(map(int,input().split())) for _ in range(N)]

used_r = [False] * (2 * N)
used_l = [False] * (2 * N)
black=[]
white=[]

for y in range(N):
    for x in range(N):
        if arr[y][x]:
            if (y%2+x%2==1): 
                white.append((y,x))
            else:
                black.append((y,x))
                
print( solve(white) + solve(black) )