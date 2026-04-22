# 1 의 갯수 즉 등 모양이 몇개인지로 구분
# 도(A) : 0 1 1 1 - 3개
# 개(B) : 0 0 1 1 - 2개
# 걸(C) : 0 0 0 1 - 1개 
# 윳(D) : 0 0 0 0 - 0개
# 모(E) : 1 1 1 1 - 4개
#    윳   도  개  걸   모
yut=['D','C','B','A','E']
for i in range(3):
    arr=list(map(int,input().split()))
    print(yut[arr.count(1)])