# Store the cars currently inside the parking lot.
# The car plate is used as the dictionary key, and the entry time is the value.
parking = {}

# Set the parking fee for each hour (in Toman).
price = 2000


# Register a new car in the parking lot.
def register_car():
    # Ask the user to enter the car's plate number.
    plate = input("Enter car plate: ")

    # Check whether this car is already registered.
    if plate in parking:
        print("This car is already in parking!")
    else:
        # Get the car's entry time and save it in the dictionary.
        entry_time = int(input("Enter entry time: "))
        parking[plate] = entry_time
        print("Car registered successfully!")


# Process a car's exit and calculate its parking cost.
def exit_car():
    # Ask for the plate number of the car that is leaving.
    plate = input("Enter car plate: ")

    # Check whether the car is currently in the parking lot.
    if plate in parking:
        # Get the car's exit time.
        exit_time = int(input("Enter exit time: "))

        # Retrieve the car's entry time from the dictionary.
        entry_time = parking[plate]

        # Calculate how many hours the car stayed.
        duration = exit_time - entry_time

        # Calculate the total cost using the hourly parking fee.
        cost = duration * price

        # Display the parking duration and the amount to pay.
        print("Parking duration:", duration, "hours")
        print("Parking cost:", cost, "Toman")

        # Remove the car from the parking lot after it exits.
        del parking[plate]

        print("Car exited successfully!")

    else:
        # Show a message if the entered plate number is not registered.
        print("Car not found!")


# Display all cars that are currently inside the parking lot.
def show_cars():
    # Check whether the parking dictionary is empty.
    if len(parking) == 0:
        print("Parking is empty!")
    else:
        print("Cars inside parking:")

        # Go through each car and display its plate and entry time.
        for plate, entry_time in parking.items():
            print("Plate:", plate, "| Entry time:", entry_time)


# Keep showing the menu until the user chooses to exit.
while True:

    # Display the available parking management options.
    print("\n- PARKING MENU -")
    print("1. Register car")
    print("2. Exit car")
    print("3. Show cars")
    print("4. Exit program")

    # Read the user's menu choice.
    choice = input("Enter your choice: ")

    # Call the function that matches the selected option.
    if choice == "1":
        register_car()

    elif choice == "2":
        exit_car()

    elif choice == "3":
        show_cars()

    elif choice == "4":
        # End the loop and close the program.
        print("Goodbye!")
        break

    else:
        # Handle any menu option that is not valid.
        print("Invalid choice!")
