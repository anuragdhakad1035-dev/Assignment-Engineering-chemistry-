# Converted from Assignment 08.ipynb
# Notebook markdown cells are preserved as Python comments.

# Assignment 8: IR Functional Group Identification

print("================================")
print(" IR FUNCTIONAL GROUP IDENTIFICATION")
print("================================")

# Store functional group ranges
functional_groups = {
    "C=O (Carbonyl)": (1680, 1720),
    "O-H (Hydroxyl)": (3200, 3600),
    "C-H (Alkane)": (2850, 3000)
}

while True:
    print("\n1. Identify Functional Group")
    print("2. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        peak = float(input("Enter IR peak value (cm-1): "))

        found = False

        for group, frequency in functional_groups.items():
            if frequency[0] <= peak <= frequency[1]:
                print("Probable Functional Group:", group)
                found = True
                break

        if not found:
            print("No matching functional group found.")

    elif choice == "2":
        print("Thank you!")
        break

    else:
        print("Invalid choice! Try again.")
