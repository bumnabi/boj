az=[-1]*26
s=input()
for i in range(len(s)):
    idx=ord(s[i])-97
    if az[idx]==-1:
        az[idx]=i
print(*az)