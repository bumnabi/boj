#https://blog.naver.com/coding_osan/223595661432
for _ in range(int(input())):
    n,m,k,d=map(int,input().split())

    B=(2*d)//(n*m*(k*(m-1)+m*(n-1)))

    if B:
        print(n*m*(k*B*(m-1) + B*m*(n-1))//2 )
    else:
        print(-1)