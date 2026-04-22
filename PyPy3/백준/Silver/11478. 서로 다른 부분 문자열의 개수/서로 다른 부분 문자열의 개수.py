s=input()
ans=set()
for i in range(1,len(s)+1):
    for j in range(len(s)+1):
        t=s[j:j+i]
        if t: ans.add(t)

print(len(ans))