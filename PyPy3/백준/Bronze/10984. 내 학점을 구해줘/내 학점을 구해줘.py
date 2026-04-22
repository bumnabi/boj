T=int(input())
for _ in range(T):
    N=int(input())

    total=0
    s=0

    for _ in range(N):
        point,score=map(float,input().split())
        total+=point 
        s+=(score*point)

    print(f'{int(total)} {s/total:0.1f}')