N=int(input())

for _ in range(N):
    n,t_idx=map(int,input().split())
    l=list(map(int,input().split()))
    l2=list(range(n))

    cnt=0
    while True:
        max_idx=l.index(max(l))

        for _ in range(max_idx):
            l.append(l.pop(0))
            l2.append(l2.pop(0))

        l.pop(0)
        cnt+=1
        pop_idx=l2.pop(0)

        if pop_idx==t_idx:
            break
        
    print(cnt)