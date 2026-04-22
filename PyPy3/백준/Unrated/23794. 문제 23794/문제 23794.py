N=int(input())
M=N+2
arr=[[' ']*M for _ in range(M)]

for y in range(M):
    for x in range(M):
        if 1<= y<M-1 and 1<=x<M-1: continue
        arr[y][x]='@'

#
for row in arr:
    print(*row,sep='')