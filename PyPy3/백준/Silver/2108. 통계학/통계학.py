from collections import Counter

N=int(input())
arr=[int(input()) for _ in range(N)]
arr.sort()

ans1=round(sum(arr)/N)
ans2=arr[N//2]
ans4=max(arr)-min(arr)

#for ans3
cnt=Counter(arr)
ans3=[]
max_cnt=0
for k,v in cnt.items():
    if max_cnt< v:
        max_cnt=v
        ans3 = [k]
    elif max_cnt==v:
        ans3.append(k)

ans3.sort()
ans3 = ans3[0] if len(ans3)==1 else ans3[1]

#answer
print(ans1)
print(ans2)
print(ans3)
print(ans4)