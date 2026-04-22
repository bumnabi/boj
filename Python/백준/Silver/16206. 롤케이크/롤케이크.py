N,M=map(int,input().split())
l=list(map(int,input().split()))
ans=0
# 10의 배수 저장
l10x=[]
# 10의 배수가 아닌수 저장
l_not_10x=[]
for i in l:
    if i%10==0: 
        l10x.append(i)
    else:
        l_not_10x.append(i)
#정렬
l10x.sort()
#10의 배수 + 10의 배수가 아닌수로 연결
for i in l10x+l_not_10x:
    #10이면 별도 컷팅 없이 ans 증가
    if i==10:
        ans+=1
    else: # 10이 아닌경우 
        # 10의 배수인경우 아닌경우 구분 : 10의 배수일때 컷회수가 1회 적다
        roll_cnt=i//10
        if i%10==0:
            cut_cnt=roll_cnt-1
        else:
            cut_cnt=roll_cnt
        # 잔여 cut 개수가 여유있으면 
        if cut_cnt <= M:
            M-=cut_cnt
            ans+=roll_cnt
        else: # 잔여 cut갯수를 모두 소모한경우 중단
            ans+=M
            M=0
        
        if M==0: break
print(ans)