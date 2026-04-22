n=int(input())
m=int(input())
s=input()

ans=0
state='X' 
i=0
cnt=0
while i<m:
    if s[i] == 'I' and state!='I':
        state = 'O'
        cnt=0
    elif s[i] == 'O'and state == 'O':
        state = 'I'
    elif s[i] == 'I' and state=='I':
        state = 'O'
        cnt += 1
    else:
        state = 'X'
        cnt =0

    #print(i, s[i],mode,cnt)
    if cnt==n:
        ans+=1 
        cnt-=1
        #print('bingo', ans, cnt)

    i+=1
print(ans)