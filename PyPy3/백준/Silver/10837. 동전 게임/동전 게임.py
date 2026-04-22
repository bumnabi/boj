K=int(input())
C=int(input())

for _ in range(C):
    M,N=map(int,input().split())
    round=max(M,N)

    remain_r=K-round
    if M >=N and M-N-remain_r <= 2:
        print(1)
    elif M < N and N-M-remain_r <= 1:
        print(1)
    else:
        print(0)