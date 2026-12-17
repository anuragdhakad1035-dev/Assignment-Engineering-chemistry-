# Converted from Assignment 03.ipynb
# Notebook markdown cells are preserved as Python comments.

# Assignment 3: Lubricants and Their Properties

print("===== LUBRICANT PROPERTY CALCULATOR =====")

# Function to calculate lubricant properties
def lubricant():
    name = input("\nEnter lubricant name: ")

    v40 = float(input("Enter kinematic viscosity at 40°C: "))
    v100 = float(input("Enter kinematic viscosity at 100°C: "))

    if v40 <= 0 or v100 <= 0:
        print("Viscosity must be greater than zero.")
        return None

    # Calculate viscosity ratio
    ratio = v40 / v100

    print("\nLubricant Name:", name)
    print("Viscosity Ratio:", round(ratio, 2))

    # Accept viscosity index from standard reference
    vi = float(input("Enter Viscosity Index (VI) from standard reference: "))

    # Flash point and fire point
    flash = float(input("Enter Flash Point (°C): "))
    fire = float(input("Enter Fire Point (°C): "))

    print("\nFlash Point:", flash, "°C")
    print("Fire Point:", fire, "°C")

    if fire > flash:
        print("Fire point is higher than flash point.")
    else:
        print("Check the entered temperature values.")

    # Cloud point and pour point
    cloud = float(input("Enter Cloud Point (°C): "))
    pour = float(input("Enter Pour Point (°C): "))

    print("\nCloud Point:", cloud, "°C")
    print("Pour Point:", pour, "°C")

    return {"name": name, "vi": vi}


# First lubricant
print("\n===== FIRST LUBRICANT =====")
oil1 = lubricant()

# Second lubricant
print("\n===== SECOND LUBRICANT =====")
oil2 = lubricant()

# Compare viscosity index
if oil1 is not None and oil2 is not None:
    print("\n===== LUBRICANT COMPARISON =====")

    print(oil1["name"], "VI:", oil1["vi"])
    print(oil2["name"], "VI:", oil2["vi"])

    if oil1["vi"] > oil2["vi"]:
        print(oil1["name"], "has a higher Viscosity Index.")
    elif oil2["vi"] > oil1["vi"]:
        print(oil2["name"], "has a higher Viscosity Index.")
    else:
        print("Both lubricants have equal Viscosity Index.")

print("\n===== PROGRAM COMPLETED =====")
