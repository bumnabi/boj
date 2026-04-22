import bisect 
def sol(N):
    #10억 까지의 모든 회문수를 만든다
    #회문 구성 : 1~99999 앞부분 + 가운데 0~9 + 앞부분 reverse는 뒷부분
    nums=set([1,2,3,4,5,6,7,8,9])
    for prefix in range(1,100000):
        if len(str(prefix)) == 5:
            nums.add( int(str(prefix)+str(prefix)[::-1]) )
            continue
        for mid in range(11):
            if mid==10: # 중간부분 생략
                nums.add( int(str(prefix)+str(prefix)[::-1]) )
            else: #중간부분이 있는 경우
                nums.add(int( str(prefix)+str(mid)+str(prefix)[::-1] ))

    # 수를 list로 변환 및 정렬
    nums=list(nums)
    nums.sort()

    # 2진 탐색
    ans=bisect.bisect_left(nums,N)
    # 탐색결과가 N이면 +1
    if nums[ans]==N: ans+=1
    print(ans)

#입력 및 실행
N=int(input())
sol(N)