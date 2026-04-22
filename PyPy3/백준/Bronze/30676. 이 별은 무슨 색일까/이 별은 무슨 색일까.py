color=[['Red',620,780],
        ['Orange',590,620],
        ['Yellow',570,590],
        ['Green',495,570],
        ['Blue',450,495],
        ['Indigo',425,450],
        ['Violet',380,425]]

v=int(input())

for c,l,r in color:
    if c=='Red' and l<= v <=r:
        print(c)
        break 
    elif l<= v <r:
        print(c)
        break