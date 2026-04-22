from itertools import combinations

#합이 100이 되는 난쟁이 조합을 찾고 출력
def sol():
    for i in combinations(arr,7):
        if sum(i)==100:
            for j in i: print(j)
            return

arr=[int(input()) for _ in range(9)]
sol()