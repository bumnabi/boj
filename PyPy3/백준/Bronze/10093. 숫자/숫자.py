a,b=map(int,input().split())
print(max(0,abs(a-b)-1))
for i in range(min(a,b)+1, max(a,b)):
    print(i, end=' ')