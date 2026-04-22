s=input()
ans=[]
for i in range(1,len(s)+1):
    ans.append(s[-i:])
ans.sort()
print(*ans,sep='\n')