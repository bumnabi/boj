#1654 랜선 자르기
#실드 2

#값 입력
K,N = map(int,input().split())
cables = []

for i in range(K):
    cables.append(int(input()))

#binary search 
start=1
end=max(cables)

#최대길이 케이블을 어떻게 나눌때 N을 만족하는지 구한다.
#나눈값이 N보다 크거나 같으면 계속 최적화를 반복하고
#N개 이상을 만족하는 마지막 mid값을 출력한다.
last_success_mid = 0
while start <= end:
    mid = (start+end) //2 

    count = 0 
    for lan_cable in cables:
        count += (lan_cable // mid)

    #print(mid, max_mid, end, count)
    if count >= N :
        last_success_mid = mid
        start = mid + 1 
    else:
        end = mid - 1 

#print('--', start, end,max_mid)
print(last_success_mid)  