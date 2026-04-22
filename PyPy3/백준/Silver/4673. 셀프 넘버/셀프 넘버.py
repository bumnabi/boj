#4673-셀프 넘버
MAX_NUM = 10001
check = [True]*MAX_NUM

for i in range(0, MAX_NUM):
    s = i
    for j in str(i):
        s += int(j)

    if s < MAX_NUM:
        check[s] = False

for i in range(MAX_NUM):
    if check[i]:
        print(i)