from operation import trim  # Importing a custom 'trim' function from the operation module
import sys  # Importing the sys module for system-level functions (like exiting the program)

# Name of the file that stores product data
PRODUCT_FILE = 'products.txt'

# Class to represent a product
class Product:
    def __init__(self, name, brand, quantity, cost_price, origin):
        # Initialize the product attributes
        self.name = name
        self.brand = brand
        self.quantity = quantity
        self.cost_price = cost_price
        self.origin = origin

    def sell(self, qty):
        # Sell a quantity of the product, giving 1 free item for every 3 bought
        free = qty // 3  # Calculate how many free items the customer gets
        total_needed = qty + free  # Total items deducted from stock
        if self.quantity <= 0:
            raise ValueError("Out of stock")  # Raise an error if no stock left
        if total_needed > self.quantity:
            raise ValueError("Insufficient stock")  # Raise an error if not enough stock
        self.quantity -= total_needed  # Deduct sold and free items from stock
        return free  # Return how many free items were given

    def restock(self, qty, new_cost=None):
        # Add quantity to the current stock, optionally update cost price
        self.quantity += qty
        if new_cost is not None:
            self.cost_price = new_cost  # Update cost price if new one is provided

    def to_line(self):
        # Return a formatted string representing the product (used for saving to file)
        return f"{self.name}, {self.brand}, {self.quantity}, {int(self.cost_price)}, {self.origin}"

# Function to read products from a text file
def read_products():
    products = []  # List to store Product objects
    try:
        with open(PRODUCT_FILE, 'r', encoding='utf-8') as f:
            for line in f:
                # Split each line by comma and trim spaces from each part
                parts = [trim(p) for p in line.split(',')]
                if len(parts) == 5:
                    # Convert the 3rd part to int (quantity) and 4th part to float (cost_price)
                    p = Product(parts[0], parts[1], int(parts[2]), float(parts[3]), parts[4])
                    products.append(p)  # Add the product to the list
    except FileNotFoundError:
        # If the file is not found, print an error and exit the program
        print("products.txt not found!")
        sys.exit(1)
    return products  # Return the list of products
