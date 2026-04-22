from collections import Counter
s=input()
cnt=Counter(s)
Zero=cnt['0']//2
One=cnt['1']//2

ans=[]
for i in s:
    if Zero and i=='0':
        ans.append('0')
        Zero-=1
    elif One and i=='1':
        One-=1
    elif not One and i=='1':
        ans.append('1')

print( ''.join(ans) )