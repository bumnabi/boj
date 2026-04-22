for _ in range(int(input())):
    n=int(input())
    a=[int(input()) for _ in range(n)]
    m=max(a)
    c=a.count(m)
    if c>1: 
        print('no winner')
    else:
        i=a.index(m)
        if m>sum(a)/2:
            print(f'majority winner {i+1}')
        else:
            print(f'minority winner {i+1}')