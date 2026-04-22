mii=lambda:map(int,input().split())
n,total_m=mii()
need_m=[]
for _ in range(n):
    p,m=mii()
    l=list(mii())
    l.sort(reverse=True)
    need_m.append(1 if p<m else l[m-1])

need_m.sort()
s=ans=0
for i in need_m:
    s+=i
    if s>total_m: break
    ans+=1
print(ans)