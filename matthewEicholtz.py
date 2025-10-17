def main():
    # full name of the user 
    name = input("What is your full name: ")
    lower_name = name.lower()
    x, y = lower_name.split()
    seven_characters = y[:7]
    first_letter = lower_name[0]
    id = first_letter + seven_characters
    print("Here is your id: ", id)

if __name__ == "__main__":
    main()