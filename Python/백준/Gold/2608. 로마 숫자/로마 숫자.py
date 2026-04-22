R=['M','CM','D','CD','C','XC','L','XL','X','IX','V','IV','I']
D=[1000,900,500,400,100,90,50,40,10,9,5,4,1]
def RtoD(rome):
 i=0
 rtn=0
 while i<len(rome):
  for k in range(13):
   l=len(R[k])
   if R[k]==rome[i:i+l]:rtn+=D[k];i+=l;break
 return rtn
def DtoR(dec):
 rtn=''
 while dec>0:
  for i in range(13):
   if dec>=D[i]:dec-=D[i];rtn+=R[i];break
 return rtn
a,b=input(),input()
dec=RtoD(a)+RtoD(b)
print(dec)
print(DtoR(dec))