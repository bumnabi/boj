n=int(input())
s=input()

ans=''
mode='WAIT_P' # 'WAIT_S' 'IGNORE_45'
for i in s:
    if mode=='WAIT_P' and i=='P':
        mode='WAIT_S'
    elif mode=='WAIT_S' and i=='S':
        mode='IGNORE_45'
    elif mode == 'IGNORE_45' and i in '45':
        continue
    elif i=='P':
        mode='WAIT_S'
    else:
        mode='WAIT_P'

    ans += i 
    #print(ans,i,mode)

print(ans)
