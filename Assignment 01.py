# Converted from Assignment 01.ipynb
# Notebook markdown cells are preserved as Python comments.

# Assignment 1: Water Analysis and Hardness Calculation

print("===== WATER QUALITY ANALYSIS =====")

# Input values
sample_volume = float(input("Enter volume of water sample (mL): "))
edta_volume = float(input("Enter volume of EDTA consumed (mL): "))
edta_molarity = float(input("Enter molarity of EDTA: "))

# Calculate total hardness
hardness = (edta_volume * edta_molarity * 100000) / sample_volume

print("\nTotal Hardness =", round(hardness, 2), "mg/L as CaCO3")

# Water hardness category
if hardness <= 60:
    print("Water Category: Soft Water")
elif hardness <= 120:
    print("Water Category: Moderately Hard Water")
elif hardness <= 180:
    print("Water Category: Hard Water")
else:
    print("Water Category: Very Hard Water")

# Additional Task
print("\n===== HARDNESS CONTRIBUTION =====")

temporary = float(input("Enter temporary hardness (mg/L): "))
permanent = float(input("Enter permanent hardness (mg/L): "))

total = temporary + permanent

if total > 0:
    temp_percentage = (temporary / total) * 100
    perm_percentage = (permanent / total) * 100

    print("Temporary Hardness Contribution =",
          round(temp_percentage, 2), "%")

    print("Permanent Hardness Contribution =",
          round(perm_percentage, 2), "%")
else:
    print("Total hardness must be greater than zero.")

print("\n===== PROGRAM COMPLETED =====")
