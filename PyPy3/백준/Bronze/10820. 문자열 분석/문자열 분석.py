def solve(s):
    lower=upper=digit=space=0
    for i in s:
        if 'a'<=i<='z':
            lower+=1
        elif 'A'<=i<='Z':
            upper+=1
        elif '0'<=i<='9':
            digit+=1
        elif i==' ':
            space+=1
    print(lower,upper,digit,space)

try:
    while True:
        solve(input())
except:
    pass