# Converted from Assignment 07.ipynb
# Notebook markdown cells are preserved as Python comments.

# Beer-Lambert Law Calculator

print("BEER-LAMBERT LAW CALCULATOR")
print("---------------------------")

# Taking input from user
A = float(input("Enter Absorbance: "))
epsilon = float(input("Enter Molar Absorptivity: "))
l = float(input("Enter Path Length: "))

# Calculating concentration
if epsilon > 0 and l > 0:
    c = A / (epsilon * l)

    print("\nConcentration =", c)
else:
    print("\nError: Epsilon and Path Length must be positive.")
