n,k=map(int,input().split())
a=list(range(1,n+1))
i=k-1
ans=[]
while a:
    ans.append(a.pop(i))
    i-=1
    i+=k 
    if a:
        i=i%len(a)

print("<",end='')
for i in ans[:-1]:
    print(i,end=", ")
print(ans[-1],end='>')