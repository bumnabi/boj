#1157 단어 공부, 브론즈1
s=input()
az=[0]*26

#입력받은 문자열을 대문자로 변환하여 개수를 카운트
for i in s:
    az[ord(i.upper())-65] += 1 

#가장 높은 빈도수의 글자를 구한다. 
m=-1   #가장 높은 빈도 수 자체를 저장
m_c=0  #빈도가 높은 수의 글자를 저장
for i in range(len(az)):
    if az[i]>m:
        m=az[i] 
        m_c=chr(i+65)
    elif az[i]==m:
        m_c ='?'

print(m_c)