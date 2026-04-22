def timeToM(time):
    h,m=map(int,time.split(':'))
    return h*60+m

S,E,ES=input().split()
S=timeToM(S)
E=timeToM(E)
ES=timeToM(ES)

d={}
ans=0
while True:
    try:
        t,nickname=input().split()
    except:
        break

    t=timeToM(t)
    if nickname not in d and t<=S:
        d[nickname]=0
    elif nickname in d and E<=t<=ES:
        d[nickname]=1

for v in d.values():
    if v==1:
        ans+=1
print(ans)