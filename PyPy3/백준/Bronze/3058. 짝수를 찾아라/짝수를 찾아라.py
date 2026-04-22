for _ in range(int(input())):
    l=list(map(int,input().split()))
    l2=[i for i in l if i%2==0]
    print(sum(l2),min(l2))