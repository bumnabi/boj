def to_base36(n):
    digits = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    if n == 0:
        return '0'
    result = ''
    while n > 0:
        n, r = divmod(n, 36)
        result = digits[r] + result
    return result

def count(s):
    for i,v in enumerate(s):
        if 'A'<=v<='Z':
            j=ord(v)-65
            nums[10+j].append(i)
        else:
            nums[int(v)].append(i)

def value_calc():
    for s in arr:
        count(s[::-1])

    for i,l in enumerate(nums):
        t,z=0,0
        for x in l:
            t+=i*36**x
            z+=35*36**x
        if z-t==0: continue
        values.append([z-t, chr(48+i) if i<10 else chr(55+i)])
    values.sort(reverse=True)
    # print(values)

def replace():
    for i in range(min(K,len(values))):
        for j in range(N):
            new_s=arr[j].replace(values[i][1],'Z')
            arr[j]=new_s

def sum_print():
    ans=0
    for s in arr:
        s=''.join(s)
        s=s.replace('_','')
        ans +=int(s,36)
    print(to_base36(ans))

#입력
N=int(input())
arr=[input() for _ in range(N)]
K=int(input())

nums=[[] for _ in range(36)]
values=[]

value_calc()
replace()
sum_print()