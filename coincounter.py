def main():
    print("Coin Counter")
    print("*====$$====*")
    print("Please enter the count of each coin type.")

    quarters = int(input("Quarters: "))
    dimes = int(input("Dimes: "))
    nickels = int(input("Nickels: "))
    pennies = int(input("Pennies: "))

    # total = (quarters * 0.25) + (dimes * 0.10) + (nickels * 0.05) 
    # print("$", + float(total))
    # print("The total of value of your change is, ${0:0.2f}" .format(total))

    total = (quarters * 25) + (dimes * 10) + (nickels * 5) + pennies
    print()
    print("The total value of your change is ${0}.{1:0>2}".format2)

if __name__ == "__main__":
    main()