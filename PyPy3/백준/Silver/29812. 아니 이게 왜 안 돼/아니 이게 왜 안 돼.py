N=int(input())
s=input()
D,M=map(int,input().split())
H,Y,U=s.count('H'),s.count('Y'),s.count('U')
HYU=min(H,Y,U)

c=0
ans=0
for i in s:
    if i in 'HYU':
        ans+=min(D*c,D+M)
        c=0
    else:
        c+=1

ans+=min(D*c,D+M)
print(ans if ans else 'Nalmeok')
print(HYU if HYU else 'I love HanYang University')