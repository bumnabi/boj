s=input()

cnt_0=0
cnt_1=0
for i,v in enumerate(s):
    if i==0:
        mode=int(v)
        if mode:
            cnt_1+=1 
        else:
            cnt_0+=1 
        continue

    if mode==1 and v=='0':
        mode=0
        cnt_0+=1
    elif mode==0 and v=='1':
        mode=1
        cnt_1+=1

print( min(cnt_0,cnt_1) )