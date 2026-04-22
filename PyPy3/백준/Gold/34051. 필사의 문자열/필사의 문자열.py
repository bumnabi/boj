N=int(input())
S=input()

ans=S
#앞에서부터 가장 큰 글자가 아닌 위치를 찾는다.
for i in range(N):
    sub_s=S[i:]
    m=max(sub_s)
    if m==S[i]: continue
    
    #max글자인 m의 위치를 찾고, 앞부분 + swap부분 + 뒷부분을 temp로 만든다.
    #모든 m에 대해서 같은 동작을 반복하고, 가장 큰값이 ans가 된다
    s_idx=0
    try:
        while True:
            max_idx=sub_s.index(m,s_idx)+1
            temp=S[:i]+sub_s[:max_idx][::-1]+sub_s[max_idx:]
            ans=max(ans,temp)
            s_idx=max_idx
    except:
        break
print(ans)