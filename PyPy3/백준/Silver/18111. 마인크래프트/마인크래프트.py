#z[] : 높이 0~256 각 블록 개수 정보를 저장. 
z=[0]*257
#입력처리 및 높이 정보 수집
h,w,b=map(int,input().split())
for y in range(h):
    l=list(map(int,input().split()))
    for v in l:
        z[v]+=1 

#높은 높이부터 낮은 높이까지 모든 높이에 대해서 조사하여
#최적의 cost 및 높이(level)을 계산해본다.
#같은 cost일때 높은 높이가 우선이기 때문에 높은 높이부터 낮은 높이 순으로 탐색
min_cost=10**10
level=-1
for i in range(len(z)-1,-1,-1):
    cost=0
    blocks = b

    #높이 i를 기준으로 cost를 계산해본다
    for j in range(len(z)):
        gap=abs(j-i)
        if i < j:
            cost +=  z[j]*gap*2
            blocks += z[j]*gap
        else:
            cost += z[j]*gap
            blocks -= z[j]*gap
        
    #print(f'>> i:{i} blocks:{blocks}  cost: {cost < min_cost} ,{cost}' )
    # 계산된 cost가 최저 cost이고, block이 부족하지 않으면
    if cost < min_cost and blocks>=0:
        min_cost = cost 
        level = i

#결과 출력
print(min_cost,level)