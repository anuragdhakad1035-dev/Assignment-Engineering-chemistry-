# Converted from Assignment 02.ipynb
# Notebook markdown cells are preserved as Python comments.

# Assignment 2: Boiler Water Treatment and Softening

print("===== BOILER WATER TREATMENT =====")

# Input values
volume = float(input("Enter volume of water (in litres): "))
calcium = float(input("Enter calcium salt hardness (mg/L as CaCO3): "))
magnesium = float(input("Enter magnesium salt hardness (mg/L as CaCO3): "))

# Calculate lime and soda requirements
lime_per_litre = 0.74 * (calcium + 2 * magnesium)
soda_per_litre = 1.06 * (calcium + magnesium)

# Total chemical requirements in grams
lime = (lime_per_litre * volume) / 1000
soda = (soda_per_litre * volume) / 1000

total = lime + soda

# Display results
print("\n===== RESULTS =====")
print("Lime Requirement =", round(lime, 2), "grams")
print("Soda Requirement =", round(soda, 2), "grams")
print("Total Chemical Requirement =", round(total, 2), "grams")


# Additional Task: Water Softening Methods

while True:
    print("\n===== WATER SOFTENING METHODS =====")
    print("1. Lime-Soda Process")
    print("2. Zeolite Process")
    print("3. Ion Exchange Process")
    print("4. Exit")

    choice = int(input("Enter your choice (1-4): "))

    if choice == 1:
        print("\nLIME-SODA PROCESS")
        print("Working Principle:")
        print("Lime and soda are added to hard water.")
        print("They convert dissolved calcium and magnesium")
        print("salts into insoluble precipitates.")

        print("\nAdvantages:")
        print("1. Economical for large-scale treatment.")
        print("2. Removes temporary and permanent hardness.")
        print("3. Suitable for boiler water treatment.")

    elif choice == 2:
        print("\nZEOLITE PROCESS")
        print("Working Principle:")
        print("Sodium zeolite exchanges sodium ions")
        print("with calcium and magnesium ions.")

        print("\nAdvantages:")
        print("1. Easy operation.")
        print("2. Continuous water softening.")
        print("3. No sludge formation during softening.")

    elif choice == 3:
        print("\nION EXCHANGE PROCESS")
        print("Working Principle:")
        print("Ion exchange resins remove dissolved ions")
        print("from water by exchanging them with H+ and OH- ions.")

        print("\nAdvantages:")
        print("1. Produces highly pure water.")
        print("2. Removes dissolved salts.")
        print("3. Suitable for industrial applications.")

    elif choice == 4:
        print("\nProgram Ended.")
        break

    else:
        print("Invalid choice! Please enter 1 to 4.")

print("\n===== THANK YOU =====")
