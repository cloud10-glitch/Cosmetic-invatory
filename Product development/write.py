# File where the product data will be saved
PRODUCT_FILE = 'products.txt'

def write_products(products):
    """
    Saves the current list of Product objects to the 'products.txt' file.
    Each product is converted into a comma-separated string using the `to_line()` method.

    Parameters:
        products (list): A list of Product objects to be written to the file.
    
    This function overwrites the file each time it is called to ensure that the
    inventory data remains up to date after a sell or restock operation.
    """
    with open(PRODUCT_FILE, 'w', encoding='utf-8') as f:
        for p in products:
            f.write(p.to_line() + '\n')  # Write each product's data as a single line

