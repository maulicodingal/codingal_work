item_1 = 0
item_2 = 0
item_3 = 0
one_customer = 0
total_sales = 0

plus_billing = True

while billing:
    name = input("Enter customer name: ")
    item_count = int(input(f"Hello {name}! How many items are you buying? "))

    if item_count <= 0:
        print("Invalid item count. Please enter a positive number.\n")
        continue

    print(f"\nBilling items for {name}:"

    total_customer = 0
    item_number = 1

    while item_number <= item_count:
        item_name = input("Enter item name: ")
        item_price = int(input("Enter item price: "))
        item_quantity = int(input("Enter item quantity: "))

        if item_price <= 0 or item_quantity <= 0:
            print("Invalid item price or item quantity. Please enter again.\n")
            continue

        item_total = price * quantity
        print(f"  {item_name}: {item_quantity} x {item_price} = {item_total}")
        total_customer += item_total

        if price < 50:
            item_1 += item_quantity
        elif price <= 100:
            item_2 += item_quantity
        else:
            item_3 += item_quantity

        item_number += 1

    customers_served += 1
    total_sales += total_customer

    print(f"\nTotal bill for {name}: {total_customer}")
    print("Billing complete!\n")

    again = input("Next customer? (yes/no): ").lower()

    if again != "yes":
        billing = False

print("\n=== Grocery Category Report ===")

for slot in range(1, 4):
    if slot == 1:
        label, total = "item 1", item_1
    elif slot == 2:
        label, total = "item_2", item_2
    else:
        label, total = "item_3", item_3

    if total > 0:
        print(f"  {label}: {total} ", end="")

        for item in range(total):
            print("*", end="")