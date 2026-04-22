#8958 OX퀴즈, 브론즈2
n=int(input())

for i in range(n):
    point=1
    ans=0
    for i in input():
        if i=='O':
            ans+=point
            point+=1
        else:
            point=1
    print(ans)