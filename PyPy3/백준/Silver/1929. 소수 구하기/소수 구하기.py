tbl=[False]*1000001
pn=[]
for i in range(2,1000001):
    if not tbl[i]:
        pn.append(i)
        for j in range(i,1000001,i):
            tbl[j]=True

m,n=map(int,input().split())
for i in pn:
    if i>n: break
    if i>=m: print(i)