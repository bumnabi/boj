N=int(input())
arr=[list(map(int,input().split())) for _ in range(N)]
ans=[0,0]
def fn(n,y,x):
  if n==1:
    k=arr[y][x]
    ans[k]+=1
    return k
  else:
    n=n//2 
    r1=fn(n,y,x); r2=fn(n,y,x+n)
    r3=fn(n,y+n,x); r4=fn(n,y+n,x+n)
    if r1==r2==r3==r4 and r1!=2:
      ans[r1]-=3
      return r1
    else:
      return 2

fn(N,0,0)
print(ans[0])
print(ans[1])