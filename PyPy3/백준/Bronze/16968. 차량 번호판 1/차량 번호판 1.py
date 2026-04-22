from math import perm

format=[]
s=input()

cnt=0
prev=''
for i in s:
    if i!=prev:
        if prev!='':
            format.append((prev,cnt))
        cnt=1
    else:
        cnt+=1
    prev=i

format.append((i,cnt))

dic={'c':26,'d':10}
ans=1
for data,cnt in format:
    if cnt<=2:
        ans*=perm(dic[data],cnt)
    elif cnt==3:
        ans*=dic[data]*(dic[data]-1)**2
    else:
        ans*=dic[data]*(dic[data]-1)**3

print(ans)
    
