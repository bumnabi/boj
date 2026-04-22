from collections import Counter

N=int(input())
nums=list(map(int,input().split()))
int(input())
target=list(map(int,input().split()))

cnt=Counter(nums)
for key in target:
    print(cnt[key],end=' ')