#start,end까지의 숫자를 연결했을때의 길이를 계산
#start와 end는 자리수가 같아야 한다. 
def fnCalc(start,end):
    num_len=len(str(start))
    result= (end-start+1)*num_len
    return result

n=input()
answer=0
#입력 값 n의 길이보다 하나 짧은 숫자까지의 총 길이합을 계산
#예를들어 4567이라면  1~999까지의 길이를 계산 
for i in range(0,len(n)-1):
    answer+=fnCalc(10**i,10**(i+1)-1)
#짜투리 길이 계산, 예시 경우 1000~4567까지의 길이를 구한다. 
answer+=fnCalc(10**(len(n)-1),int(n) )
print(answer)