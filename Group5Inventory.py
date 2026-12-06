#Dictionary
inventory = { "Laptop": 8, "Monitor": 15, "Keyboard": 4, "Mouse": 21, "Printer": 3}

# Display each product and its quantity
print("     INVENTORY:")
print("Laptop:", inventory.get("Laptop"))
print("Monitor:", inventory.get("Monitor"))
print("Keyboard:", inventory.get("Keyboard"))
print("Mouse:", inventory.get("Mouse"))
print("Printer:", inventory.get("Printer"))

# Start the count at zero
count = 0

# Identify the products with fewer than 10 units and reorder them
print("\nProducts with less than 10 units:")

if inventory.get("Laptop") < 10:
    print("Laptop")
    count = count + 1

if inventory.get("Monitor") < 10:
    print("Monitor")
    count = count + 1

if inventory.get("Keyboard") < 10:
    print("Keyboard")
    count = count + 1

if inventory.get("Mouse") < 10:
    print("Mouse")
    count = count + 1

if inventory.get("Printer") < 10:
    print("Printer")
    count = count + 1

# Get the total units of inventory
total = (inventory.get("Laptop") + inventory.get("Monitor") + inventory.get("Keyboard") + inventory.get("Mouse") + inventory.get("Printer"))

# Display the results
print("Total number of units in inventory:", total)

print("Products that need reorder:", count)