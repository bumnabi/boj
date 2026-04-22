s=input()
J='JOI'
I='IOI'
ans_j,ans_i=0,0
for i in range(len(s)-2):
    if s[i:i+3]==J: ans_j+=1
    if s[i:i+3]==I: ans_i+=1
print(ans_j)
print(ans_i)