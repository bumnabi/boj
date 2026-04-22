#5585 거스름돈, 브론즈 2
coins = [500,100,50,10,5,1]
m=1000-int(input())

ans=0
for i in coins:
    ans += m//i
    m = m%i

print(ans)