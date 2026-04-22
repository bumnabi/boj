mii = lambda : map(int, input().split())
N, K = mii()
arr = list(mii())

total_arr = []
total = 0
for a in arr:
    total += a
    total_arr.append(total)

total_arr.sort(reverse=True)
print(sum(total_arr[:K]))
