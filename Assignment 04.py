# Converted from Assignment 04.ipynb
# Notebook markdown cells are preserved as Python comments.

# Assignment 4: Polymer Classification and Identification

polymers = {
    "PVC": {
        "type": "Thermoplastic",
        "monomer": "Vinyl Chloride",
        "properties": "Strong, durable and chemical resistant",
        "applications": "Pipes, cables and flooring",
        "biodegradable": "No"
    },

    "PMMA": {
        "type": "Thermoplastic",
        "monomer": "Methyl Methacrylate",
        "properties": "Transparent, lightweight and weather resistant",
        "applications": "Lenses, windows and vehicle lights",
        "biodegradable": "No"
    },

    "Teflon": {
        "type": "Thermoplastic",
        "monomer": "Tetrafluoroethylene",
        "properties": "Non-stick, heat resistant and chemically stable",
        "applications": "Non-stick cookware, seals and insulation",
        "biodegradable": "No"
    },

    "Nylon-6": {
        "type": "Thermoplastic",
        "monomer": "Caprolactam",
        "properties": "Strong, tough and abrasion resistant",
        "applications": "Textiles, ropes and machine parts",
        "biodegradable": "No"
    },

    "Nylon-6,6": {
        "type": "Thermoplastic",
        "monomer": "Hexamethylene diamine and Adipic acid",
        "properties": "High strength and wear resistance",
        "applications": "Tyres, fabrics and gears",
        "biodegradable": "No"
    },

    "Polyester": {
        "type": "Thermoplastic",
        "monomer": "Ethylene glycol and Terephthalic acid",
        "properties": "Strong, lightweight and wrinkle resistant",
        "applications": "Clothing, bottles and packaging",
        "biodegradable": "No"
    },

    "Phenol-formaldehyde resin": {
        "type": "Thermosetting",
        "monomer": "Phenol and Formaldehyde",
        "properties": "Hard, heat resistant and electrical insulating",
        "applications": "Switches, handles and electrical parts",
        "biodegradable": "No"
    },

    "Urea-formaldehyde resin": {
        "type": "Thermosetting",
        "monomer": "Urea and Formaldehyde",
        "properties": "Hard, rigid and good electrical insulator",
        "applications": "Plywood, adhesives and furniture",
        "biodegradable": "No"
    },

    "Buna-N": {
        "type": "Elastomer (Synthetic Rubber)",
        "monomer": "1,3-Butadiene and Acrylonitrile",
        "properties": "Oil resistant and flexible",
        "applications": "Oil seals, hoses and gloves",
        "biodegradable": "No"
    },

    "Buna-S": {
        "type": "Elastomer (Synthetic Rubber)",
        "monomer": "1,3-Butadiene and Styrene",
        "properties": "Abrasion resistant and elastic",
        "applications": "Tyres, footwear and conveyor belts",
        "biodegradable": "No"
    },

    "PLA": {
        "type": "Thermoplastic (Biodegradable)",
        "monomer": "Lactic Acid",
        "properties": "Biodegradable and compostable under suitable conditions",
        "applications": "Packaging, disposable cups and 3D printing",
        "biodegradable": "Yes"
    }
}

print("===== POLYMER CLASSIFICATION SYSTEM =====")

while True:
    print("\nAvailable Polymers:")

    for name in polymers:
        print("-", name)

    print("\n1. Search Polymer")
    print("2. Show Biodegradable Polymers")
    print("3. Show All Polymers")
    print("4. Exit")

    choice = input("\nEnter your choice: ")

    if choice == "1":
        name = input("Enter polymer name: ").strip()

        found = None
        for polymer in polymers:
            if polymer.lower() == name.lower():
                found = polymer
                break

        if found:
            p = polymers[found]

            print("\n===== POLYMER DETAILS =====")
            print("Name:", found)
            print("Type:", p["type"])
            print("Monomer:", p["monomer"])
            print("Properties:", p["properties"])
            print("Applications:", p["applications"])
            print("Biodegradable:", p["biodegradable"])
        else:
            print("Polymer not found!")

    elif choice == "2":
        print("\n===== BIODEGRADABLE POLYMERS =====")

        for name, data in polymers.items():
            if data["biodegradable"] == "Yes":
                print(name)

    elif choice == "3":
        print("\n===== ALL POLYMERS =====")

        for name, data in polymers.items():
            print(name, "-", data["type"])

    elif choice == "4":
        print("\nProgram Ended.")
        break

    else:
        print("Invalid choice! Please try again.")

print("\n===== THANK YOU =====")
