n,c=map(int,input().split())
l=list(map(int,input().split()))
dic={}

for i in l:
    if i in dic:
        dic[i]+=1
    else:
        dic[i]=1

last=-1
ans=[]
# print(dic)
for cur_v in sorted(dic.values(),reverse=True):
    if cur_v==last: continue
    for k,v in dic.items():
        if v==cur_v:
            for _ in range(v):
                ans.append(k)
    last=cur_v
print(*ans)