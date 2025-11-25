Rows=int(input("Enter number of rows:"))
if Rows%2==0:
    halfDiamondRow=int(Rows/2)
else:
    halfDiamondRow=int(Rows/2)+1
Space=halfDiamondRow-1
for i in range(1,halfDiamondRow+1):
    for j in range(1,Space+1):
        print(end=" ")
    Space-=1
    Number=1
    for j in range(2*i-1):
        print(end=str(Number))
        Number+=1
    print()
Space=1
for i in range(1,halfDiamondRow+1):
    for j in range(1,Space+1):
        print(end=" ")
    Space+=1
    Number=1
    for j in range(1,2*(halfDiamondRow-i)):
        print(end=str(Number))
        Number+=1
    print()