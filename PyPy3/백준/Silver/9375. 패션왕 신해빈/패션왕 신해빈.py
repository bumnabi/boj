def calc(d):
    ans=1 
    for key in d:
        ans*=(len(d[key])+1)
    return (ans-1)

for i in range(int(input())):
    dic = {}
    for i in range(int(input())):
        item,category = input().split()

        if category not in dic:
            dic[category] = [item]
        else:
            dic[category].append(item)
    print(calc(dic))