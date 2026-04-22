a,b,c = list(map(int,input().split()))
ans = 0
for i in range(c+1):
    ans = a // b
    y = a % b
    a = y*10
print(ans)