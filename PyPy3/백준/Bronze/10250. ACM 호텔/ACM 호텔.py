for _ in range(int(input())):
    H,W,N=map(int,input().split())
    ho,floor=divmod(N,H)
    if floor==0:
        print(f'{H}{ho:02}')
    else:
        print(f'{floor}{ho+1:02}')