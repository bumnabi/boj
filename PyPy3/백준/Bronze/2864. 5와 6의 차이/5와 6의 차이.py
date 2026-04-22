#2864 5와 6의 차이,브론즈 2 
s1,s2 = input().split()

def change( s, a, b):
    ans = ""
    for i in s:
        if i==a:
            ans+=b
        else:
            ans += i 

    return int(ans)

n_max1 = change(s1,"5","6")
n_max2 = change(s2,"5","6")

n_min1 = change(s1,"6","5")
n_min2 = change(s2,"6","5")

# print(n_min1,n_min2,n_max1,n_max2)
print(n_min1+n_min2,n_max1+n_max2)
