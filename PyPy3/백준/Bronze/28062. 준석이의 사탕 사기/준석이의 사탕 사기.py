N=int(input())
l=list(map(int,input().split()))
l.sort()

ans=sum(l)
if ans%2:
  for i in l:
      if i%2:
          ans-=i
          break 
      
print(ans)