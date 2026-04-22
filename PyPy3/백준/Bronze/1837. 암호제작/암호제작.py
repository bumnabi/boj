
pn=[]
visited=[False]*1000001
def fn_gen_pn():
    for i in range(2,1000001):
        if not visited[i]:
            pn.append(i)
            for j in range(i,1000001,i):
                visited[j]=True

fn_gen_pn()
p,k=map(int,input().split())

isgood=True
value=-1
for i in pn:
    if i >= k: break 
    if p%i==0:
        isgood=False  
        value=i
        break 

if isgood:
    print('GOOD')
else:
    print('BAD',value)
