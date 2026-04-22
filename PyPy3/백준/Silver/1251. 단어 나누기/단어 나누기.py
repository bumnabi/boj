word=input()

ans=chr(127)
for i in range(1,len(word)):
    for j in range(i+1,len(word)):
        t=word[:i][::-1]+word[i:j][::-1]+word[j:][::-1]
        ans=min(ans,t)
print(ans)