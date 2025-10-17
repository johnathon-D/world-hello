 #a = 139
 #b = 98424893948284200528839580108302535
 #c = (a // b) * b + (a % b) 
 #print(c)
import math
import pdb

def main():

    a = float(input("a = "))
    b = float(input("b = "))
    c = float(input("c = "))
    d = math.sqrt(b * b - 4 * a * c)
    root1 = (-b + d) / (2 * a)
    root2 = (-b - d) / (2 * a)
    print("\nroots = {0:0.3f}, {1:0.3f}" .format(root1,root2))
 
    if str(excObj) == "math domain error":
        print("\nno roots")
    
    
    print("\nno roots")

if __name__ == "__main__":
    main()
