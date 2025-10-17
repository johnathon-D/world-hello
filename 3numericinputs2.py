def main():

# gather the inputs 
    x = int(input("x = "))
    y = int(input("y = "))
    z = int(input("z = "))


# compute the maximum
    if x > y and x > z:
        print("x is the maximum")
    if y > x and y > z:
        print("y is the maximum")
    if z > x and z > y:
        print("z is the maximum")
    if z == x == y:
        print("x, y, and z are the maximum")
    if x == y and x > z and y > z:
        print("x and y are the maximum")
    if x == z and x > y and z > y:
        print("x and z are the maximum")
    if z == y and z > x and y > x:
        print("y and z are the maximum")

    
            

if __name__ == "__main__":
    main()