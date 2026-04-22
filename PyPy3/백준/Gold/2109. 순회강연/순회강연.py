# 기본 알고리즘
# 날짜를 오름차순으로 정렬하고, 날짜별 profit을 ans heapq에 추가한다. 
# ans heapq에서 현재 day 수 만큼만 남기고 제거한다.
# 현재 날짜가 3이면, 가장 큰값 3개만 남겨야 한다.
# 모든 데이터에 대해서 반복한다.

import sys
import heapq

def sol():
    ans=[]
    prev_d=arr[0][1]
    for p,d in arr:
        if prev_d==d: # 같은 날짜는 ans에 추가한다.
            heapq.heappush(ans,p)
        else:
            #마지막 날짜(prev_d) 보다 많은 잉여 갯수는 pop해준다
            #ans에서 가장 큰 값 prev_d 갯수 만큼만 남긴다!
            for _ in range(len(ans)-prev_d):
                heapq.heappop(ans)
            heapq.heappush(ans,p)
        prev_d=d

    for _ in range(len(ans)-prev_d):
        heapq.heappop(ans)
    print(sum(ans))

if __name__=='__main__':
    R=sys.stdin.readline
    N=int(R())
    arr=[tuple(map(int,R().split())) for _ in range(N)]
    arr.sort(key=lambda x:x[1])#날짜 오름차순으로 정렬한다.

    if N==0: 
        print(0)
    else:
        sol()