print("selet your ride type: ")
print("1. Bike")
print("2. Car")

choice = int(input("Enter your choice (1 or 2): "))
if choice == 1:
    print("what type of bike ?")
    print("1 scooty\n")
    print("2 scooter\n")
    
    choice_bike = int(input("Enter your bike choice (1 or 2): "))
    if choice_bike == 1:
        print("You have selected Scooty. Enjoy your ride!")
    else:
        print("You have selected Scooter. Enjoy your ride!")

elif choice == 2:
    print("what type of car ?")
    print("1 sedan\n")
    print("2 suv\n")
    
    choice_car = int(input("Enter your car choice (1 or 2): "))
    if choice_car == 1:
        print("You have selected Sedan. Enjoy your ride!")
    else:
        print("You have selected SUV. Enjoy your ride!")
else:
    print("Invalid choice. Please select either 1 or 2.")

