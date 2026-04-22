h,m,s=map(int,input().split(':'))
h2,m2,s2=map(int,input().split(':'))

s1=h*3600+m*60+s 
s2=h2*3600+m2*60+s2

if s2<s1:
    s2+=24*3600
ans=s2-s1
h3=ans//3600
m3=(ans%3600) // 60
s3=(ans%3600) % 60
print(f'{h3:02}:{m3:02}:{s3:02}')