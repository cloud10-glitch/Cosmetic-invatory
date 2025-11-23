# Import necessary functions and classes from local modules
from read import read_products, Product  # Handles reading product data from file and defines Product class
from write import write_products         # Handles saving updated product data to file
from operation import trim, invoice_file, COMPANY, ADDRESS  # Utility functions and constants
import datetime                          # For generating timestamps and dates in invoices

# Function to display all current products in inventory
def display_products(products):
    """
    Displays a formatted table of the available products in the inventory,
    showing product name, brand, quantity available, cost price, and origin.
    This helps users easily review stock before selling or restocking.
    """
    print("\n" + "="*30 + " Product Inventory " + "="*30)
    print("Product           Brand           Qty   Cost    Origin")
    print("-"*75)
    for p in products:
        # Each attribute is aligned using ljust to maintain table format
        print(p.name.ljust(18) + p.brand.ljust(16) + str(p.quantity).ljust(6) + str(round(p.cost_price, 2)).ljust(8) + p.origin)
    print("="*75 + "\n")

# Function to handle product selling and generate a sales invoice
def sell_flow(products):
    """
    Prompts user for a customer name and allows selling multiple products in a loop.
    For every 3 items purchased, 1 additional item is given for free (promotion).
    After selling, it generates and saves an invoice containing all details of the transaction.
    """
    customer = trim(input("Customer name: "))
    cart = []  # List to store products sold, quantity, and free items for the invoice

    while True:
        name = trim(input("Select to Buy product(or write done to exit): "))
        if name.lower() == 'done':
            break  # Exit selling loop when 'done' is entered
        prod = next((x for x in products if x.name.lower() == name.lower()), None)  # Search product by name
        if not prod:
            print("Product not found.")
            continue
        try:
            qty = int(trim(input(" Qty: ")))  # Number of items customer wants to buy
            free = prod.sell(qty)             # Try to sell product; free items calculated
        except ValueError as ve:
            print(" ", ve)  # Print error like "Out of stock" or "Insufficient stock"
            continue
        cart.append((prod, qty, free))  # Add to the cart for invoice generation
        print("  " + str(qty) + " + " + str(free) + " free")  # Show items and free items

    if not cart:
        return  # If nothing was bought, exit

    # Build invoice header
    header = [
        " " * 20 + COMPANY,
        " " * 20 + ADDRESS,
        "",
        "Customer Name: " + customer,
        "Date of Purchase: " + str(datetime.date.today()),
        "\n" + "="*30 + " Invoice " + "="*30
    ]

    # Add table headers for invoice content
    rows = ["Product         Brand         Qty  Free  Unit    Total ", "-"*60]
    total = 0

    # Calculate line items and total
    for item in cart:
        prod, qty, free = item
        unit_price = prod.cost_price * 2  # Selling price is double the cost price
        line_price = qty * unit_price     # Total for this product line
        total += line_price
        row = prod.name.ljust(15) + prod.brand.ljust(13) + str(qty).ljust(5) + str(free).ljust(5) + str(round(unit_price, 2)).ljust(8) + str(round(line_price, 2))
        rows.append(row)

    # Finalize invoice summary
    rows.append("-"*60)
    rows.append("Grand Total: ".ljust(48) + str(round(total, 2)))
    rows.append("="*60)
    rows.append("Thank you for shopping with us!")
    rows.append("Owner: Oti Limbu")

    # Save invoice to a uniquely named text file
    invoice_file("invoice_" + customer, header, rows)

# Function to handle product restocking and generate restock report
def restock_flow(products):
    """
    Prompts user for a supplier name and allows restocking multiple products in a loop.
    Users can optionally update the cost price of restocked items.
    After restocking, it generates and saves a restock note for record-keeping.
    """
    supplier = trim(input("Supplier name: "))
    restock_items = []  # List to store restocked products and their quantity

    while True:
        name = trim(input("Select a product to Restock (or done): "))
        if name.lower() == 'done':
            break
        prod = next((x for x in products if x.name.lower() == name.lower()), None)
        if not prod:
            print("Product not found.")
            continue
        try:
            qty = int(trim(input(" Qty: ")))
            cost_input = trim(input(" Input New cost (or blank): "))
            new_cost = float(cost_input) if cost_input else None
            prod.restock(qty, new_cost)  # Update quantity and cost if applicable
        except ValueError:
            print(" Invalid input.")
            continue
        restock_items.append((prod, qty))
        print("  Restocked " + str(qty))

    if not restock_items:
        return  # If nothing was restocked, exit

    # Build restock note header
    header = [
        " " * 20 + COMPANY,
        " " * 20 + ADDRESS,
        "",
        "Supplier: " + supplier,
        "Date: " + str(datetime.date.today()),
        "\n" + "="*30 + " Re-Stock Note " + "="*30
    ]

    rows = ["Product         Brand         Qty    Cost   Line ", "-"*60]
    total = 0

    # Add restock line items and calculate total cost
    for item in restock_items:
        prod, qty = item
        line_price = prod.cost_price * qty
        total += line_price
        row = prod.name.ljust(15) + prod.brand.ljust(13) + str(qty).ljust(5) + str(round(prod.cost_price, 2)).ljust(8) + str(round(line_price, 2))
        rows.append(row)

    # Finalize restock summary
    rows.append("-"*60)
    rows.append("Grand Total: ".ljust(48) + str(round(total, 2)))
    rows.append("="*60)
    rows.append("Thank you for your service!")
    rows.append("Owner: Oti Limbu")

    # Save restock note to a uniquely named text file
    invoice_file("restock_" + supplier, header, rows)

# Main program loop for user interaction
def main():
    """
    Main function that loads product data and displays a menu to the user.
    The user can choose to sell products, restock inventory, or exit the system.
    After each sell/restock, the updated product data is saved to file.
    """
    products = read_products()  # Load product list from file
    while True:
        # Display menu options
        print("1. Sell\n2. Restock\n3. Exit")
        choice = trim(input("Choose [1-3]: "))
        if choice == '1':
            display_products(products)  # Show current inventory
            sell_flow(products)         # Start selling process
            write_products(products)    # Save updated product data
        elif choice == '2':
            display_products(products)  # Show current inventory
            restock_flow(products)      # Start restocking process
            write_products(products)    # Save updated product data
        elif choice == '3':
            break  # Exit the application
        else:
            print("Invalid choice")  # Handle invalid input

# Run the main function when the script is executed directly
if __name__ == '__main__':
    main()
