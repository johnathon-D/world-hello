import os 
import sys

def main():
    number = int(input("Enter your birth month as a number: "))
    if number == 1:
        print("January")
    elif number == 2:
        print("Febuary")
    elif number == 3:
        print("March")
    elif number == 4:
        print("April")
    elif number == 5:
        print("May")
    elif number == 6:
        print("June")
    elif number == 7:
        print("July")
    elif number == 8:
        print("August")
    elif number == 9:
        print("September")
    elif number == 10:
        print("October")
    elif number == 11:
        print("Novmeber")
    elif number == 12:
        print("December")
    else: 
        print("Sorry for the inconvenience, but your input is wrong. Please try again. ")
        os.execv(sys.executable, ['python'] + sys.argv)
    
if __name__ == "__main__":
        main()