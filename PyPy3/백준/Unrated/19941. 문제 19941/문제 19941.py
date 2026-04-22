#19941 햄버거 분배  2020년 1차 대회 중등부 1번

#입력받고 리스트 형으로 변환
n,k=map(int,input().split())
tbl = list(input())

count = 0
#print(*tbl)

#값이 Person이면 리스트 항목의 앞뒤 K 범위에서 
#안먹은 햄버거를 찾아서 먹는다. 먹은 햄버거는 eat로 변경
for i,c in enumerate(tbl):
    if tbl[i] == 'P':
        for j in range(-k+i,k+i+1):
            if 0<=j<n and tbl[j]=='H':
                tbl[j]='e'
                count += 1 
                break

# 결과 출력
#print(*tbl)
print(count) 