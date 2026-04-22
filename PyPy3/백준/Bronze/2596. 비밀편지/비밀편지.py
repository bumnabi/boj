#2596 비밀편지, 브론즈1

#코드값과 코드값에 해당하는 글자
code=['000000','001111','010011','011100',
    '100110','101001','110101','111010']
alphabet='ABCDEFGH'
ans=''

#code값과 입력값을 비교하여 1글자까지 다르면 True
#2글자 이상 다르면 False 
def fn(code_v,ins):
    count=0 
    for c,i in zip(code_v,ins):
        if c!=i: count+=1 
    return False if count > 1 else True 


# 입력
n=int(input())
msg=input()
#입력값을 6글자 단위로 n번 검사
for i in range(n):
    target_str=msg[i*6:(i+1)*6:]
    #target_string을 전체 code값에 대해서 검사
    isfind=False 
    for j in range(len(code)):
        #한글자 이하로 다르면 코드에 해당하는 글자를 연결
        if fn( code[j],target_str ):
            ans+=alphabet[j]
            isfind=True
    #1글자 이하 다른 코드가 없으면 종료
    if not isfind:
        ans = i+1
        break

print(ans)