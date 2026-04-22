def sort(si):
    global S
    i=l.index(max(l[si:si+S+1]),si)
    for j in range(i,si,-1):
        l[j-1],l[j]=l[j],l[j-1]
        S-=1

N=int(input())
l=list(map(int,input().split()))
S=int(input())
l_sorted=sorted(l,reverse=True)

for i in range(N):
    if l[i]!=l_sorted[i]: sort(i)
    if S==0: break
print(*l)