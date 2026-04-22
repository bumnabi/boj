#14697 방 배정하기, 브론즈2
a,b,c,n=map(int,input().split())

find=False
for i in range(n//a + 1):
    for j in range(n//b + 1):
        for k in range(n//c +1):
            if i*a + j*b + k*c == n:
                find=True
                break 
        if find: break 
    if find: break

print(1 if find else 0)