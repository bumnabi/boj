#21758 꿀따기
#입력
n = int(input())
h = list(map(int,input().split())) #honeys

#누적합 계산
t=0
sumH = [0]*n
for i in range(n):
    t += h[i]
    sumH[i]=t

max_honey=0
#모든 경우의 수 구하기
for i in range(1, n-1):
    #왼쪽 벌통 (가운데 벌=현재까지누적합-왼쪽벌+오른쪽 벌)
    #벌통(0)  왼쪽벌(i) 오른쪽벌(n-1)
    L=sumH[i]-h[i] + sumH[n-2]-h[i]

    #중간벌통 (왼쪽벌=현재위치까지 누적합-벌1) (오른쪽 벌=오른쪽벌 앞까지 누적합-벌통앞까지 누적합)
    #왼쪽벌(0) 벌통(i) 오른쪽벌 (n-1)
    M=(sumH[i]-h[0]) + sumH[n-2]-sumH[i-1]

    #오른쪽 벌통 (왼쪽벌=끝까지 누적합-왼벌-오른벌) (오른쪽 벌=전체 누적합-현재위치 누적합)
    #왼쪽벌(0) 오른쪽벌(i) 벌통(n-1)
    R= (sumH[n-1]-h[0]-h[i])  + (sumH[n-1]-sumH[i]) 

    #print(i,'-',L,M,R,max_honey)
    max_honey=max(L,M,R,max_honey)

#결과 출력
print(max_honey)