d = int(input())

if d < 0: 
    print("\nno roots")
else: 
    if d == 0:
        root = -b / (2 * a)
        print("\ndouble root at", root)
    else: 
        print("Does not work")