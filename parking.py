parking = {}
price = 2000

def register_car():
    plate = input("Enter car plate: ")

    if plate in parking:
        print("This car is already in parking!")
    else:
        entry_time = int(input("Enter entry time: "))
        parking[plate] = entry_time
        print("Car registered successfully!")

def exit_car():
    plate = input("Enter car plate: ")

    if plate in parking:
        exit_time = int(input("Enter exit time: "))

        entry_time = parking[plate]

        duration = exit_time - entry_time

        cost = duration * price

        print("Parking duration:", duration, "hours")
        print("Parking cost:", cost, "Toman")

        del parking[plate]

        print("Car exited successfully!")

    else:
        print("Car not found!")

def show_cars():
    if len(parking) == 0:
        print("Parking is empty!")
    else:
        print("Cars inside parking:")

        for plate, entry_time in parking.items():
            print("Plate:", plate, "| Entry time:", entry_time)


while True:

    print("\n- PARKING MENU -")
    print("1. Register car")
    print("2. Exit car")
    print("3. Show cars")
    print("4. Exit program")

    choice = input("Enter your choice: ")

    if choice == "1":
        register_car()

    elif choice == "2":
        exit_car()

    elif choice == "3":
        show_cars()

    elif choice == "4":
        print("Goodbye!")
        break

    else:
        print("Invalid choice!")
