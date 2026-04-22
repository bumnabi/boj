count=0
ans=0
for _ in range(10):
    minus,plus=map(int,input().split())
    count=count+plus-minus 
    ans=max(ans,count)

print(ans)