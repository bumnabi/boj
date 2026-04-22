#2747 피보나치 수, 브론즈 2   (Bottom up)
fibo = [0,1]
n = int(input())

for i in range(2,n+1):
    fibo.append(fibo[i-2]+fibo[i-1])

# print(fibo)
print(fibo[-1])