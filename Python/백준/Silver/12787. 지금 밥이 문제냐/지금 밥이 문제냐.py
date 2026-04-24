def IPv8ToDecimal(s):
    l=s.split('.')
    b=''
    for i in l:
        b+=f'{int(i):08b}'
    print(int(b,2))

def DecimalToIPv8(n):
    s=f'{int(n):066b}'[2:]
    rs=s[::-1]
    ans=[]
    for i in range(0,len(rs),8):
        ans.append(str(int('0b'+rs[i:i+8][::-1],0)))
    ans.reverse()
    print('.'.join(ans))

N=int(input())
for _ in range(N):
    a,b=input().split()
    if a=='1':
        IPv8ToDecimal(b)
    else:
        DecimalToIPv8(b)