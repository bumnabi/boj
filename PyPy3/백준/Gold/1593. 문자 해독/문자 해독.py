from collections import defaultdict

w_len,s_len=map(int,input().split())
w=input()
s=input()

w_cnt=defaultdict(int)
for i in w:
    w_cnt[i]+=1

window=defaultdict(int)
for i in s[:w_len]:
    window[i]+=1

ans=int(window==w_cnt)
for i in range(w_len,s_len):
    l,r=s[i-w_len],s[i]
    window[l]-=1
    if window[l]==0:
        del window[l]
    window[r]+=1
    ans+=int(window==w_cnt)
print(ans)