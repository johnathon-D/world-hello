theme_parks = ["EPCOT", "Hollywood Studios", "Majic Kingdom", "Animal Kingdom"]
def show_parks():
    print("=" * 40)
    print("{0:^40}".format(theme_parks[0]))
    print("{0:^40}".format(theme_parks[1]))
    print("{0:^40}".format(theme_parks[2]))
    print("{0:^40}".format(theme_parks[3]))

show_parks()