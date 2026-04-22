#1268, 실버5

#변수 초기화 및 입력
n=int(input())
tbl = []
count_person = [0]*n 
for i in range(n):
    tbl.append( list(map(int,input().split())) )

#사람별로 카운트
for p1 in range(n):
    count=0
    for p2 in range(n):
        if p1==p2: continue
        #p1과 P2가 5년동안 같은 반이 된적이 한번이라도 있으면 count
        for year in range(5):
            if tbl[p1][year]==tbl[p2][year]: 
                count+=1
                break  
    count_person[p1] = count 

#print(count_person)
#가장 많은 수의 사람을 찾는다
ans=0
max=-1
for i in range(n):
    if count_person[i] > max:
        max=count_person[i]
        ans=i+1 

print(ans)