#입력 
n,s=map(int,input().split())
nums=list(map(int,input().split()))

answer=0
#1~부터 2**n 까지 범위를 
#2진수 변환하여 모든 경우의 수를 구한다. 
for i in range(1,2**n):
    #2진수로 문자열로 변환  n이 5 i가 1일때 00001 과 같이 0이 채워진다. 
    bin_s=f'{bin(i)[2:]:>0{n}}'
    sub_sum=0
    #j는 nums에 대한 idx이고, v는 '0'또는 '1' 이다.
    for j,v in enumerate(bin_s):
        v=int(v)
        #v==1일때의 sum_sum에 값을 누적
        sub_sum+= nums[j] if v else 0
    #sub_sum==s이면 bingo 
    if sub_sum==s: answer+=1 
#결과 출력
print(answer)
