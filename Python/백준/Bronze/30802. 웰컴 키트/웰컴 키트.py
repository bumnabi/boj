n=int(input())
shirts=list(map(int,input().split()))
unit_t,unit_p=map(int,input().split())

t_total=0
for i in shirts:
    t_total += i//unit_t
    if i%unit_t != 0:
        t_total += 1  

print(t_total)
print(n//unit_p,n%unit_p)