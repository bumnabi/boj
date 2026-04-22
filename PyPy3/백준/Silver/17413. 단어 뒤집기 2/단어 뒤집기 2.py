def split_reverse(a,b):
    s2=s[a:b].split()
    temp=''
    for i in s2:
        temp+=i[::-1]+' '
    return temp.rstrip()

s=input()
pos=[]

for i,v in enumerate(s):
    if v=='<':
        a=i
    elif v=='>':
        pos.append((a,i))

ans=''
last=-1
a,b=0,len(s)+1
if len(pos)==0:
    ans=split_reverse(0,len(s)+1)
else:
    ans=split_reverse(0,pos[0][0])
    for a,b in pos:
        if last!=-1:
            ans+=split_reverse(last,a)
        ans+=s[a:b+1]
        last=b+1
    ans+=split_reverse(last,len(s)+1)
print(ans)