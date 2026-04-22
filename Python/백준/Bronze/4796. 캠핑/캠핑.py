#4796 캠핑, 브론즈1

# 전체 휴가일 v기간  
# 연속하는 날짜 p일 중
# l일동안 사용 할때 
# 최대로 가능한 이용일 수를 계산
ans=0
idx=1
while True:
    l,p,v = map(int,input().split())

    if l==p==v==0:
        break 
    ans=(v//p)*l 
    ans += min( v%p, l)
    print(f'Case {idx}: {ans}')
    idx+=1 

#문제에서 제시되지 않지만 꼭 해봐야 하는 TC

#30을 8로 나눈 나머지가 3보다 클때 및 3(l)보다 작을경우
#3 8 30
#3 8 26

#ans
#12
#11