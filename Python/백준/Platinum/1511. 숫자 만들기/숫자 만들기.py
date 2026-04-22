l=list(map(int,input().split()))
ans=[0]
while True:
    for i in range(len(l)-1,-1,-1):
        if sum(l[:i])+sum(l[i+1:]) < l[i]:
            ans.append(i)
            l[i]-=1
            break
    for i in range(len(l)-1,-1,-1):
        if l[i] and i != ans[-1]:
            ans.append(i)
            l[i]-=1
            break
    else:
        break
print( int(''.join( map(str,ans))))