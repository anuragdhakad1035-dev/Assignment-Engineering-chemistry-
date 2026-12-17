# Converted from Assignment 06.ipynb
# Notebook markdown cells are preserved as Python comments.

# Wavelength to Frequency and Wavenumber Conversion

# Speed of light in m/s
c = 3 * 10**8

# Input wavelength in micrometres
wavelength = float(input("Enter wavelength in micrometres: "))

# Convert micrometres into metres
lam = wavelength * 10**-6

# Calculate frequency
frequency = c / lam

# Calculate wavenumber in cm^-1
wavenumber = 1 / (wavelength * 10**-4)

# Display results
print("Frequency =", frequency, "Hz")
print("Wavenumber =", wavenumber, "cm^-1")
