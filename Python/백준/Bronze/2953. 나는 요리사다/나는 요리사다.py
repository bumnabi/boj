m=0
for i in range(5):
 s=sum(list(map(int,input().split())))
 if m<s: m,idx=s,i+1
print(idx,m)