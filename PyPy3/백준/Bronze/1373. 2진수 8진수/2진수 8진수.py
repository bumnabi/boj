s=input()

zero_pad=len(s)%3
if zero_pad:
    s='0'*(3-zero_pad) + s

for i in range(0,len(s),3):
    print(int(s[i:i+3],2),end='')

# for i in range(0,len(s),3):
#     dec=0
#     for idx,v in enumerate(s[i:i+3]):
#         dec+=int(v)*(2**(2-idx))
#     print(dec,end='')