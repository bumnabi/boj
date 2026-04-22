Adrian='ABC'*34
Bruno='BABC'*25
Goran='CCAABB'*17

stu_ans=[Adrian,Bruno,Goran]
names=['Adrian','Bruno','Goran']

N=int(input())
coll_ans=input()

ans_idx=[]
ans_max=-1
for i in range(len(stu_ans)):
    cnt=0
    for a,s in zip(coll_ans,stu_ans[i]):
        if a==s: cnt+=1 
    
    if ans_max < cnt:
        ans_max = cnt
        ans_idx = [i]
    elif ans_max == cnt:
        ans_idx.append(i)

print(ans_max)
for i in ans_idx:print(names[i])