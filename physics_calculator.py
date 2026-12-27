def get_number(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Please enter a number.")


print("Basic Physics Calculator")
print("1. Calculate speed")
print("2. Calculate acceleration")

choice = input("Choose 1 or 2: ")

if choice == "1":
    distance = get_number("Distance (meters): ")
    time = get_number("Time (seconds): ")

    if distance < 0 or time <= 0:
        print("Distance must be 0 or greater, and time must be greater than 0.")
    else:
        speed = distance / time
        print(f"Speed: {speed:.2f} m/s")

elif choice == "2":
    initial_velocity = get_number("Initial velocity (m/s): ")
    final_velocity = get_number("Final velocity (m/s): ")
    time = get_number("Time taken (seconds): ")

    if time <= 0:
        print("Time must be greater than 0.")
    else:
        acceleration = (final_velocity - initial_velocity) / time
        print(f"Acceleration: {acceleration:.2f} m/s²")

else:
    print("Please choose 1 or 2.")
