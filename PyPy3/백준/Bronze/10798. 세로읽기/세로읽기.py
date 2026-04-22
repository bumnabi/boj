#10798 세로읽기, 브론즈1
arr =[]

#문자열에 공백을 붙여서 길이 15로 만든다
for i in range(5):
    a=input()
    arr.append(a + (15-len(a))*' ')

ans=''
#공백이 아닌 모든 문자열을 연결한다.
for x in range(15):
    for y in range(5):
        ans += arr[y][x] if arr[y][x]!=' ' else ''

print(ans)