def main():
    cost = 21 # How much does each shirt cost?
    print("Hi! We are selling t-shirts for ${}...".format(cost))
    payment = int(input("Payment: $"))

    if payment < cost: 
        print("You owe me more money.")

    if payment > cost:
        print("I owe you some change.")

cost = main()