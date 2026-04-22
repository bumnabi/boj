N=int(input())
ans=0
for i,v in enumerate(input()):
    ans = ans + (ord(v)-96)* (31**i)
    ans %= 1234567891
print(ans)
