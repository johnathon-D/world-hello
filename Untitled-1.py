def main(): 
    total = 0 
    n = 10
    for i in range(n):
        x = float(input("enter a number >> "))
        total = total + x 

    avg = total / n
    print("Average = {0:0.2f}".format(avg))
          
if __name__ == "__main__":
    main()