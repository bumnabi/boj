n=int(input())
ans=0
for i in range(1,n+1):
    s=str(i)
    if len(s)<=2:
        ans+=1
        continue
    
    gap=int(s[0])-int(s[1])
    for i in range(1,len(s)):
        if gap!=int(s[i-1])-int(s[i]):
            break
    else:
        ans+=1

print(ans)