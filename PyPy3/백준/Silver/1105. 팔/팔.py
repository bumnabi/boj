#실행시간이 최적화된 코드 : 문자열 길이만큼만 반복
# 1.두 문자열을 앞에서 부터 체크한다.
# 2.문자열 값이 서로 다르면 break
# 3.문자열이 값이 모두 8이면 count 

#문제가 10자리보다 긴 경우라면 
#brute force 방식으로 풀이가 안되고 아래와 같이 해야 한다.
ans=0
A,B=input().split()
if len(A)==len(B):
  for a,b in zip(A,B):
    if a!=b: break
    if a=='8': ans+=1
print(ans)