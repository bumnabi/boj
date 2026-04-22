while True:
    s=input()
    if s=='#': break

    s=s.lower()
    print(s[0],s.count(s[0])-1)