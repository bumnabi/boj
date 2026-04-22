A=[str(i) for i in range(10)]+[chr(i) for i in range(65,91)]
s,m=input().split()
m=int(m)

n=len(s)
ans=0
for idx,v in enumerate(s):
    ans+=A.index(v)*m**(n-idx-1)
print(ans)