n = int(input())
data = list(map(int, input().split()))

for i in range(n-1, 0, -1):
    #앞에 값이 뒤에 값보다 작으면
    if data[i-1] < data[i]:
        #끝에서 부터 data[i-1] 보다 큰 값을 다시 찾는다.
        #큰 값들중 가장 작은 작은값을 찾기 위해서 끝에서부터 다시 훓는다. 
        for j in range(n-1, 0, -1):
            if data[i-1] < data[j]:
                #찾았으면 서로 swap 
                data[i-1], data[j] = data[j], data[i-1]
                #i까지는 data에서 취하고, i 이후의 값들을 정렬하여 끝에 붙인다. 
                data = data[:i] + sorted(data[i:])
                for i in data:
                    print(i, end=' ')
                exit()
print(-1)
# 내가 몰랐던 원리
# 1. 앞에 값이 뒤에 값보다 작은곳이 다음 변경할 곳
# 2. 뒤에서 부터 찾아서 나오는 [i]보다 큰값은 큰값중 가장 작다 