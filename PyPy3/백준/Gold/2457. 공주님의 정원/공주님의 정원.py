N=int(input())
arr=[list(map(int,input().split())) for _ in range(N)]
arr.sort()

flower_s=[3,1]
flower_e=[3,1]
c_s=[0,0]
c_e=[0,0]
success=False
ans=0

for sm,sd,em,ed in arr:
  if [sm,sd]<=flower_e and [em,ed]>c_e:
    c_s=[sm,sd]
    c_e=[em,ed]
  elif flower_e < [sm,sd] and [sm,sd]<=c_e:
    flower_s=c_s[:]
    flower_e=c_e[:]
    c_s=[sm,sd]
    c_e=[em,ed]
    ans+=1 

    if flower_e>[11,30]:
      success=True
      break
  
    if c_e>[11,30]:
      ans+=1
      success=True
      break

if not success and c_e>[11,30]:
  success=True
  ans+=1

print(ans if success else 0)