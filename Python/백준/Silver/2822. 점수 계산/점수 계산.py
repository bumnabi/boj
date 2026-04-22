arr=[]
for i in range(8):
    arr.append([int(input()),i+1])
arr.sort()

ans_sum=0
ans_idx=[]
for s,i in arr[3:]:
    ans_sum+=s
    ans_idx.append(i)
print(ans_sum)
ans_idx.sort()
print(*ans_idx)