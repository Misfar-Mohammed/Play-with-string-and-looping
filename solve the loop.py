for i in range(4):        
    for j in range(5):    
        if j == 2:
            print("0", end=" ")
        else:
            print("X", end=" ")
    print()
print() 

for i in range(4):     
    for j in range(5):    
        if j == 2:
            print("0", end=" ")
        elif (i == 1 or i == 2) and (j == 1 or j == 3):
            print("0", end=" ")
        else:
            print("X", end=" ")
    print()