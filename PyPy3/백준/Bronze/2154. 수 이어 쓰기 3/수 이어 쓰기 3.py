N=input()
L=len(N)

S=''
cnt=0
for i in range(1,int(N)+1):
    S+=str(i)
    cnt+=len(str(i))
    if len(S)<L: continue
    if N in S:
        ans=cnt-(len(S)-1 - S.index(N))
        break
    else:
        S=S[-L:]
    
print(ans)