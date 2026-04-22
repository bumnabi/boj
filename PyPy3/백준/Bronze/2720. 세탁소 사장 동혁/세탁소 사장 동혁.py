# 거스름돈을 cent 단위 및
# 큰값에서 작은값으로 순으로 저장
coin=[25,10,5,1]

# n번 반복
for _ in range(int(input())):
    money=int(input())
    ans=[]
    for j in coin:
        #돈을 코인으로 나눈 몫은 동전의 갯수
        ans.append(money//j)
        #나눈 나머지는 잔액
        money%=j
    #결과 출력
    print(*ans)