import pytesseract #imports python library to connect code to Tesseract OCR 
from PIL import Image #allow python to handle .jpg/.png files 
import re #regex to find patterns 
import pandas as pd #create tabled 
from pathlib import Path #helps python work with files and folder path 

# direct Python to tesseract.exe file
pytesseract.pytesseract.tesseract_cmd = r"C:\Users\rahul\AppData\Local\Programs\Tesseract-OCR\tesseract.exe"

def find(pattern, text, group=1):
    match = re.search(pattern, text, re.IGNORECASE)
    return match.group(group).strip() if match else None


def extract_invoice_data(image_path):
    # Open the invoice image
    image = Image.open(image_path)

    # Convert image to text using OCR
    text = pytesseract.image_to_string(image)

    # Store extracted data here
    data = {}

    # File name
    data["file_name"] = Path(image_path).name

    # Header fields
    data["invoice_type"] = find(r"(TAX INVOICE)", text)
    data["date"] = find(r"Date[:\s]+([0-9]{1,2}-[A-Za-z]{3}-[0-9]{4})", text)
    data["due_date"] = find(r"Due Date[:\s]+([0-9]{1,2}-[A-Za-z]{3}-[0-9]{4})", text)
    data["po_number"] = find(r"PO Number[:\s]*([A-Za-z0-9\-]+)", text)

    # Extract emails
    emails = re.findall(
        r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}",
        text
    )

    data["seller_email"] = emails[0] if len(emails) > 0 else None
    data["buyer_email"] = emails[1] if len(emails) > 1 else None

    # Amount fields
    data["subtotal"] = find(r"SUB_TOTAL[:\s]+([0-9]+\.[0-9]{2})", text)
    data["discount"] = find(r"DISCOUNT\([0-9.]+%\)[:\s\-\(\)]+([0-9]+\.[0-9]{2})", text)
    data["tax"] = find(r"TAX:VAT\s*\([0-9.]+%\)[:\s]+([0-9]+\.[0-9]{2})", text)
    data["total"] = find(r"\bTOTAL[:\s]+([0-9]+\.[0-9]{2})", text)
    data["currency"] = find(r"\bTOTAL[:\s]+[0-9]+\.[0-9]{2}\s+([A-Z]{3})", text)

    return data



# This is the folder where your invoice images are stored.
folder_path = r"C:\Users\rahul\OneDrive\Desktop\invoice-data-extractor\sample images"

# Find all JPG images in the folder
image_files = list(Path(folder_path).glob("*.jpg"))

print("Looking inside:", Path(folder_path).resolve())
print("Number of images found:", len(image_files))
print("Images found:", image_files)

results = []

# Process each invoice image
for image_file in image_files:
    print("Processing:", image_file.name)
    invoice_data = extract_invoice_data(image_file)
    results.append(invoice_data)

# Convert results into a table
df = pd.DataFrame(results)

output_path = r"C:\Users\rahul\OneDrive\Desktop\invoice-data-extractor\extracted_invoices.csv"

# Save to CSV
df.to_csv(output_path, index=False)

print(df)
print("Saved to:", output_path)