for _ in range(int(input())):
    l=list(map(int,input().split()))
    l.sort()

    if l[-2]-l[1]>=4:
        print('KIN')
    else:
        print(sum(l[1:-1]))