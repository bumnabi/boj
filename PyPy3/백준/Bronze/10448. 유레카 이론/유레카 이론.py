def check(n):
    for a in tri_num:
        for b in tri_num:
            if n-a-b>0 and is_tri_num[n-a-b]:
                return 1 
    return 0 

tri_num=[]
is_tri_num=[False]*1001

for i in range(1,50):
    a=i*(i+1)//2
    if a>1000: break 
    tri_num.append(a)
    is_tri_num[a]=True

for _ in range(int(input())):
    print(check(int(input())))