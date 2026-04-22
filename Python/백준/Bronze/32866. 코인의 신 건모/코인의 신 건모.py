원금=int(input())
손실비율=int(input())

손실금액=원금*손실비율*0.01
잔액=원금-손실금액

answer=round((손실금액/잔액)*100,6)
print(answer)