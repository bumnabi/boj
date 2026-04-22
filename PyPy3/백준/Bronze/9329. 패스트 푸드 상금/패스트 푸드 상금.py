
for _ in range(int(input())):
    N,M=map(int,input().split())
    arr=[]
    for _ in range(N):
        l=list(map(int,input().split()))
        arr.append([l[-1]]+l[1:-1])
    sticker=[0]+list(map(int,input().split()))

    arr.sort(reverse=True)
    ans=0
    #큰 상금의 스티커 셋 부터 제출한다. 
    #더 이상 해당 세트를 제출 할수 없을때 까지 반복하고, 다음 스티커 셋으로 넘어간다.
    for l in arr:
        repeat=True
        while repeat:
            repeat=False
            for idx in l[1:]:
                #스티커 idx값이 0이면 중단
                if sticker[idx]==0: 
                    break
                #0이 아니면 1장 제출
                else:
                    sticker[idx]-=1
            else: #break없이 모든 스티커 제출시에 계속 반복 및 상금 누적
                ans+=l[0]
                repeat=True
    print(ans)