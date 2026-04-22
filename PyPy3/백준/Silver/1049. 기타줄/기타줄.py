N,M=map(int,input().split())

min_pac=10**10
min_each=10**10
for _ in range(M):
    package,each=map(int,input().split())
    min_pac=min(min_pac,package)
    min_each=min(min_each,each)

need_pac=N//6
if N%6:
    need_pac+=1
case1=need_pac*min_pac
case2=min_each*N
remain=N-(need_pac-1)*6
case3=(need_pac-1)*min_pac + remain*min_each

print(min(case1,case2,case3))