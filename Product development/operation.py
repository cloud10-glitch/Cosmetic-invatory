from datetime import datetime

# Company constants
COMPANY = 'WeCare Beauty & Skin Care'
ADDRESS = 'Budanilkhantha 10, Kathmandu'

# Removes leading and trailing spaces from a string (custom implementation of str.strip())
def trim(s):
    start = 0
    while start < len(s) and s[start] == ' ':
        start += 1
    end = len(s) - 1
    while end >= start and s[end] == ' ':
        end -= 1
    return s[start:end+1]

# Generates and writes an invoice to a text file
def invoice_file(prefix, header, rows):
    # Create a timestamp string for a unique filename
    ts = datetime.now().strftime('%Y-%m-%d_%H%M%S')
    filename = prefix + "_" + ts + ".txt"
    
    # Open the file for writing
    with open(filename, 'w', encoding='utf-8') as f:
        # Write header lines first
        for h in header:
            f.write(h + '\n')
        # Write each row of invoice content
        for r in rows:
            f.write(r + '\n')
    
    # Notify the user of the saved invoice file
    print("Invoice saved as " + filename)

