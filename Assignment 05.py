# Converted from Assignment 05.ipynb
# Notebook markdown cells are preserved as Python comments.

# Assignment 5: Periodic Properties and Electronic Configuration

elements = [
    ("Hydrogen", "H", 1),
    ("Helium", "He", 2),
    ("Lithium", "Li", 3),
    ("Beryllium", "Be", 4),
    ("Boron", "B", 5),
    ("Carbon", "C", 6),
    ("Nitrogen", "N", 7),
    ("Oxygen", "O", 8),
    ("Fluorine", "F", 9),
    ("Neon", "Ne", 10),
    ("Sodium", "Na", 11),
    ("Magnesium", "Mg", 12),
    ("Aluminium", "Al", 13),
    ("Silicon", "Si", 14),
    ("Phosphorus", "P", 15),
    ("Sulphur", "S", 16),
    ("Chlorine", "Cl", 17),
    ("Argon", "Ar", 18),
    ("Potassium", "K", 19),
    ("Calcium", "Ca", 20)
]

# Aufbau order
orbitals = [
    ("1s", 2, 1),
    ("2s", 2, 2),
    ("2p", 6, 2),
    ("3s", 2, 3),
    ("3p", 6, 3),
    ("4s", 2, 4),
    ("3d", 10, 3),
    ("4p", 6, 4)
]

def electronic_configuration(z):
    remaining = z
    config = []
    last_orbital = None

    for orbital, capacity, shell in orbitals:
        if remaining <= 0:
            break

        electrons = min(remaining, capacity)
        config.append(orbital + str(electrons))
        remaining -= electrons
        last_orbital = (orbital, shell)

    return config, last_orbital


print("===== ELECTRONIC CONFIGURATION CALCULATOR =====")

while True:
    print("\n1. Find Electronic Configuration")
    print("2. Show First 20 Elements")
    print("3. Exit")

    choice = input("\nEnter your choice: ")

    if choice == "1":

        z = int(input("Enter atomic number (1-20): "))

        if z < 1 or z > 20:
            print("Please enter atomic number between 1 and 20.")
            continue

        name, symbol, atomic_number = elements[z - 1]

        config, last = electronic_configuration(z)

        # Calculate period
        period = max(int(item[0]) for item in config)

        # Calculate block
        orbital = last[0]
        block = orbital[-1] + "-block"

        # Calculate valence electrons
        valence = sum(
            int(item[-1]) for item in config
            if int(item[0]) == period
        )

        # Classification
        if block == "d-block":
            classification = "Transition Element"
        elif block == "f-block":
            classification = "Inner Transition Element"
        else:
            classification = "Representative Element"

        print("\n===== ELEMENT DETAILS =====")
        print("Element Name:", name)
        print("Symbol:", symbol)
        print("Atomic Number:", z)
        print("Electronic Configuration:", " ".join(config))
        print("Period:", period)
        print("Block:", block)
        print("Valence Electrons:", valence)
        print("Classification:", classification)

    elif choice == "2":

        print("\n===== FIRST 20 ELEMENTS =====")
        print("Atomic No.  Symbol  Element")

        for name, symbol, number in elements:
            print(number, "        ", symbol, "     ", name)

    elif choice == "3":
        print("\nProgram Ended.")
        break

    else:
        print("Invalid Choice! Try Again.")

print("\n===== THANK YOU =====")
