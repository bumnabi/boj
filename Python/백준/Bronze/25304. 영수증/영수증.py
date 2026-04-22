M=int(input())
t=0
for _ in range(int(input())):
    m,c=map(int,input().split())
    t+=m*c
print('Yes' if M==t else 'No')