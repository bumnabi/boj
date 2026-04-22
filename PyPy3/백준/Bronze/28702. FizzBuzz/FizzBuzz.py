last_i=0
for i in range(3):
    A=input()
    if A.isdecimal():
        N=int(A)+3-i

if N%3==0 and N%5==0:
    print('FizzBuzz')
elif N%3==0 and N%5!=0:
    print('Fizz')
elif N%3!=0 and N%5==0:
    print('Buzz')
else:
    print(N)