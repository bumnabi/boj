T,X=map(int,input().split())
N=int(input())
for _ in range(N):
    __ = int(input())
    times=list(map(int,input().split()))

    if X not in times:
        print('NO')
        break
else:
    print('YES')