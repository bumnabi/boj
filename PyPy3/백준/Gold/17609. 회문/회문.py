l = []

# 입력 
n = int(input())

for i in range(n):
    l.append(input())

# 주어진 문자열이 펠린드롬인지 판단
# return 0=펠린드롬, 1=유사 팰린드롬, 2=아님 
def pcheck(s):
    left,right = 0, len(s)-1

    while left < right:
        # 같으면 다음 위치로 idx 변경 
        if s[left] == s[right]:
            left += 1
            right -= 1
        # 다르면 
        else:
            #left, right가 1차이면 한글자를 버리면 유사 팰리드롬
            if abs(left-right)==1:
                return 1 
            
            #길이가 홀수인지 짝수인지에 따라 슬라이싱할 인덱스가 달라진다.
            #왼쪽을 하나 버리거나, 오른쪽을 하나 버린 경우를 모두 구하고 비교해본다.
            case1 = case2 = 2 
            s = s[left:right+1]
            mid = len(s) // 2
            if len(s) %2 ==0 :
                # print('case1',s,s[1:mid], s[:mid:-1])
                # print('case2',s,s[0:mid-1], s[-2:mid-1:-1])
                case1 = 1 if s[1:mid] == s[:mid:-1] else 2 
                case2 = 1 if s[0:mid-1] == s[-2:mid-1:-1] else 2
            else:
                # print('case3',s,s[1:mid+1], s[:mid:-1])
                # print('case4',s,s[0:mid], s[-2:mid-1:-1])
                case1 = 1 if s[1:mid+1] == s[:mid:-1] else 2 
                case2 = 1 if s[0:mid] == s[-2:mid-1:-1] else 2

            return min(case1,case2)
            
    return 0 

# 입력 문자열에 대해서 순차적으로 결과 호출
for i in l:
    print(pcheck(i))