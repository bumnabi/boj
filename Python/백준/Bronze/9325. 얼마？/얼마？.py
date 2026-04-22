for _ in range(int(input())):
    car=int(input())
    option=0
    for _ in range(int(input())):
        a,b=map(int,input().split())
        option += a*b
    print(car+option)