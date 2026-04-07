print("1. Kilometer to Meter")
print("2. Meter to Kilometer")
print("3. Celsius to Fahrenheit")

choice = input("Enter choice: ")

if choice == "1":
    km = float(input("Enter kilometer: "))
    print("Meters:", km * 1000)

elif choice == "2":
    m = float(input("Enter meter: "))
    print("Kilometers:", m / 1000)

elif choice == "3":
    c = float(input("Enter Celsius: "))
    print("Fahrenheit:", (c * 9/5) + 32)

else:
    print("Invalid choice")