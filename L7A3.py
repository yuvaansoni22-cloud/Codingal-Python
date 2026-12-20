
# Display the ride options
print("Pick a ride:")
print("1. Bike")
print("2. Car")

choice = int(input("Enter your ride: [1/2]: "))

if choice == 1:
    print("Which bike?")
    print("1. Tricycle")
    print("2. Bicycle")

    choicea = int(input("Pick a bike: [1/2]: "))

    # Check which bike the person selected
    if choicea == 1:
        print("You have picked Tricycle")
    elif choicea == 2:
        print("You have picked Bicycle")
    else:
        print("INVALID BIKE!")

elif choice == 2:
    print("Which car?")
    print("1. Sedan")
    print("2. XUV")

    choiceb = int(input("Enter which car: [1/2]: "))

    # Check which car the user selected
    if choiceb == 1:
        print("You have picked Sedan")
    elif choiceb == 2:
        print("You have picked XUV.")
    else:
        print("INVALID CAR!")
else:
    # Display error for an invalid ride choice :
    print("INVALID RIDE!")

      