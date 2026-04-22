s=list(input())

ans=0
a=sum(map(int,s))
while a>=10:
    a=sum(map(int,s))
    ans+=1
    s=str(a)
    # print(ans,s)

print(ans)
print( 'NO' if a%3 else 'YES')