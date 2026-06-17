print("Choose what you want to find:")
print("1. Find perimeter of a circle")
print("2. Find area of a circle")

choice = int(input("Enter your choice (1 or 2): "))
radius = float(input("Enter the radius of the circle: "))
if choice == 1:
    perimeter = 2 * 3.14 * radius
    print(f"The perimeter of the circle is: {perimeter}")
elif choice == 2:
    area = 3.14 * radius ** 2
    print(f"The area of the circle is: {area}")
else:
    print("Invalid choice. Please enter 1 or 2.")