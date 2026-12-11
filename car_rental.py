choice = 0
model = 0
x = 0
y = 0
extra_days = 0
extra_hours = 0

days = 0
hours = 0
tot_amount = 0
Acc_num = 0
charges = 0
newhour_rent = 0
newday_rent = 0

name = ""
user_id = ""
payment_id = ""
Acc_type = ""
st_date = ""
st_time = ""
end_date = ""
end_time = ""


def select_car():
    global choice, model, x, y, days, hours, tot_amount
    global name, user_id, Acc_type, Acc_num
    global st_date, st_time, end_date, end_time

    print("\n                      **** Available Cars ****\n")
    print(" 1. Toyota Corolla       2. Suzuki Mehran\n")
    print(" 3. Honda Civic          4. Land Cruiser\n")
    print(" 5. Suzuki Cultus        6. Exit\n")

    choice = int(input("Enter choice = "))

    print("\nEnter Model of your Car (above 2009): ", end="")
    model = int(input())

    if model < 2010 or model >= 2026:
        print("Car not available! Please select a model above 2009.")
    else:
        print("Car available successfully!")

    print("\n                      **** Car Details ****\n")
    print("Model            :", model)

    if choice == 1:
        x = 5000
        y = 400
        print("Car              : Toyota Corolla")
        print("Horse Power      : 84-138 hp")
        print("Fuel Type        : Petrol")
        print("Seating Capacity : 5 persons")
        print("Rent per day     :", x)
        print("Rent per hour    :", y)

    elif choice == 2:
        x = 2500
        y = 300
        print("Car              : Suzuki Mehran")
        print("Horse Power      : 39 hp")
        print("Fuel Type        : Petrol")
        print("Seating Capacity : 5 persons")
        print("Rent per day     :", x)
        print("Rent per hour    :", y)

    elif choice == 3:
        x = 10000
        y = 700
        print("Car              : Honda Civic")
        print("Horse Power      : 127-176 hp")
        print("Fuel Type        : Petrol")
        print("Seating Capacity : 5 persons")
        print("Rent per day     :", x)
        print("Rent per hour    :", y)

    elif choice == 4:
        x = 45000
        y = 2500
        print("Car              : Toyota Land Cruiser")
        print("Horse Power      : 409-415 hp")
        print("Fuel Type        : Petrol")
        print("Seating Capacity : 7 persons")
        print("Rent per day     :", x)
        print("Rent per hour    :", y)

    elif choice == 5:
        x = 5000
        y = 400
        print("Car              : Suzuki Cultus")
        print("Horse Power      : 67 hp")
        print("Fuel Type        : Petrol")
        print("Seating Capacity : 5 persons")
        print("Rent per day     :", x)
        print("Rent per hour    :", y)

    elif choice == 6:
        print("Exiting the program...")

    else:
        print("Invalid choice entered!")

    print("\n\n                      **** Agreement ****")
    print("Note: All terms and conditions are mandatory.")
    print("You pay for any car damage.")
    print("Extra charges for late arrival.")
    print("40 minutes grace period")
    print("1 hour late: 10% extra charge")
    print("1 day late: 50% extra charge")
    print("All rental conditions must be followed")

    print("Agree to terms and conditions?")
    print("1) Yes")
    print("2) No")

    choice = int(input("Enter choice = "))

    if choice == 2:
        print("You must agree to the terms and conditions to proceed.")
        print("Program end.....")
        return

    print("\nEnter time period you want:")
    days = float(input("Enter Days = "))
    hours = float(input("Enter Hours = "))

    tot_amount = (days * x) + (hours * y)

    print("\nTotal Amount = PKR", tot_amount)

    print("\nPlease enter your details:")
    name = input("Name          : ")
    user_id = input("User ID       : ")

    print("\n                 **** Payment Details ****")
    Acc_type = input("Account Type   : ")
    Acc_num = float(input("Account number : "))

    print("\n60% payment done successfully!")
    print("40% remaining =", tot_amount * 0.4)

    if days < 0 or hours < 0:
        print("Invalid input! Days and hours must be non-negative.")

    print("\nEnter Rental time:")
    st_date = input("Starting Date: ")
    st_time = input("Starting Time: ")

    print("\nEnd Date:", end=" ")
    end_date = input()

    print("End Time:", end=" ")
    end_time = input()


def return_car():
    global choice, x, y, extra_days, extra_hours
    global charges, newday_rent, newhour_rent, tot_amount

    print("Car reaches late ?")
    print("1. Yes   2. No\n")

    choice = int(input("Enter choice = "))

    if choice == 1:
        newday_rent = x + (x * 0.50)
        newhour_rent = y + (y * 0.10)

        extra_days = int(input("Number of days: "))
        extra_hours = int(input("Number of hours: "))

        charges = (extra_days * newday_rent) + (extra_hours * newhour_rent)

        print("Late charges =", charges)
        print("Total Amount to pay =", charges + (tot_amount * 0.4))

    elif choice == 2:
        print("Car returned successfully!")
        print("Total remaining =", tot_amount * 0.4)

    else:
        print("Invalid choice!")


def exit_program():
    print("\nProgram Exiting...")


while True:
    print("\n")
    print("                      **** Welcome to Car Rental System ****")
    print("1. Select Car\n")
    print("2. Return Car\n")
    print("3. Exit Program....\n")

    menu_choice = int(input("Enter choice = "))

    if menu_choice == 1:
        select_car()

    elif menu_choice == 2:
        return_car()

    elif menu_choice == 3:
        exit_program()
        break

    else:
        print("Invalid choice entered!")