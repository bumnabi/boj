def solution(s):
    ans=0
    cnt_a=0
    cnt_b=0
    cnt_b_all=0 

    for i in s:
        if i=='A':
            cnt_a+=1 
        elif i=='B' and cnt_a:
            cnt_a-=1
            ans+=1 
    
    for i in s:
        if i=='B':
            cnt_b+=1 
            cnt_b_all+=1 
        elif i=='C' and cnt_b:
            cnt_b-=1
            ans+=1 
    
    return str(min(ans, cnt_b_all))

print( solution(input()) )