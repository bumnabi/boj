n=int(input())
for _ in range(n):
    l=input().split()
    s=float(l[0])
    for i in l[1:]:
        if i=='@':
            s*=3
        elif i=='%':
            s+=5
        elif i=='#':
            s-=7
    print(f'{s:0.2f}')