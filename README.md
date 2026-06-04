# OCR-Based Invoice Data Extractor

This is a simple Python project that extracts useful information from invoice images and saves the results into a CSV file.

## Project Background

TL;DR: I went for an interview for a Data Management Intern role, and during the “Do you have any questions for us?” segment, I asked what major challenges the firm currently faces when working with difficult datasets.

They mentioned that one recurring issue was having to manually refer to physical invoices whenever employees needed to search for information or update their database. I did not get the role in the end, but the problem genuinely intrigued me.

I wanted to see whether I could apply what I had learned in school to build a simple solution, so I decided to take it on as a personal project.

## Dataset Used

For this project, I used the FATURA dataset, which is a synthetic invoice image dataset built for document analysis and intelligent document processing.

It contains 10,000 invoice images across 50 different invoice layouts, with labelled fields such as dates, vendor details, line items, and totals. Since the data is fully synthetic, it avoids privacy issues that would normally come with using real financial documents.

For this first version, I focused on one invoice format only.

## What This Project Does

The program:

1. Reads invoice images from a folder
2. Uses Tesseract OCR to convert each image into text
3. Uses regex to extract important fields
4. Stores the extracted values in a table
5. Saves the final output as a CSV file

## Fields Extracted

The extractor currently pulls out:

* Invoice type
* Date
* Due date
* PO number
* Seller email
* Buyer email
* Subtotal
* Discount
* Tax
* Total
* Currency

## Tech Stack

* Python
* Tesseract OCR
* pytesseract
* Pillow
* Regex
* pandas

## How It Works

The basic workflow is:

Invoice Image
→ OCR Text Extraction
→ Regex Pattern Matching
→ Structured Data
→ CSV Output

## Understanding Regex

Regex, short for regular expressions, is basically a way to search for patterns inside text.

In this project, after OCR converts an invoice image into plain text, the code still needs to know which parts of the text are important. For example, the invoice may contain a lot of words, but I only want specific information such as the date, PO number, email address, subtotal, tax, and total amount.

This is where regex comes in. Instead of manually reading through the text, regex lets me tell Python what kind of pattern to look for.

For example, an email usually follows this pattern:

[name@company.com](mailto:name@company.com)

So I used a regex pattern to find text that has letters, numbers, or common email symbols before the `@`, followed by a domain name, a dot `.`, and an ending like `com`, `net`, `org`, or `sg`.

Another example is the invoice date. In my invoice format, the date appears like this:

Date: 20-Mar-2008

The regex pattern tells Python to first look for the word `Date`, then accept a colon or spaces, and finally extract the date value in the format `DD-Mmm-YYYY`.

In simple terms, regex acts like a search filter. It helps the program find specific types of information inside messy OCR text and turn them into clean, structured data.

## How to Run

First, install the required Python libraries:

pip install -r requirements.txt

Make sure Tesseract OCR is installed on your computer.

Then, update the Tesseract path in the Python file if needed:

pytesseract.pytesseract.tesseract_cmd = r"C:\Users\rahul\AppData\Local\Programs\Tesseract-OCR\tesseract.exe"

After that, run the Python file:

python invoice-data-extractor.py

## Output

The program saves the extracted invoice data into a CSV file:

extracted_invoices.csv

The output contains one row per invoice image, with the extracted fields stored in separate columns.

## What I Learned

Through this project, I learned how OCR, regex, and pandas can be used together to convert unstructured invoice images into structured data.

This helped me better understand how document processing can reduce manual data entry work in a business setting.
