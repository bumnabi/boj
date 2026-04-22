N=int(input())
for i in range(1,N+1):
    l=list(map(int,input().split()))[1:]
    l.sort()
    print(f'Class {i}')
    gap=0
    for j in range(1,max(2,len(l))):
        gap=max(gap,l[j]-l[j-1])
    print(f'Max {l[-1]}, Min {l[0]}, Largest gap {gap}')