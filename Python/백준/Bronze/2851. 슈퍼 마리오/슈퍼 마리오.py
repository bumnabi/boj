ans=0
for _ in range(10):
    a=int(input())
    if ans+a>=100:
        if ans+a-100<=100-ans:
            ans+=a
        break
    ans+=a
print(ans)