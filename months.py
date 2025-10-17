import pdb

def main():
    # months is used as a lookup string
    months = "JanFebMArAprMayJunJulAugSepOctNovDec"

    # get input from user
    month = (int(input("What month do you wish to choose: ")))

    # Compute starting position of the desired month in the string
    i = (month - 1) * 3

    # Grab the appropiate slice from months 
    abbrev = months[i:i+3]

    # print to user 
    print(months)
    print("You entered", month)
    print(i)
    print(abbrev)

    pdb.set_trace()

if __name__ == "__main__":
    main()
