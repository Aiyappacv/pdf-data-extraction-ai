import re
import json

with open("raw_text.txt", "r", encoding="utf-8") as f:
    text = f.read()

data = {
    "document_type": "Invoice",
    "invoice_number": None,
    "invoice_date": None,
    "seller": None,
    "buyer": None,
    "total_amount": None,
    "tax": None
}

# Improved patterns
invoice_no = re.search(r"INVOICE[:\s]*([A-Z0-9\-]+)", text, re.IGNORECASE)
date = re.search(r"DATE[:\s]*([0-9/]+)", text, re.IGNORECASE)
seller = re.search(r"^(CONTOSO LTD\.)", text, re.MULTILINE)
buyer = re.search(r"CUSTOMER NAME[:\s]*([A-Z\s]+)", text, re.IGNORECASE)
total = re.search(r"\bTOTAL\s*\$([0-9.]+)", text)
tax = re.search(r"SALES TAX\s*\$([0-9.]+)", text)

if invoice_no:
    data["invoice_number"] = invoice_no.group(1)

if date:
    data["invoice_date"] = date.group(1)

if seller:
    data["seller"] = seller.group(1)

if buyer:
    data["buyer"] = buyer.group(1).strip()

if total:
    data["total_amount"] = total.group(1)

if tax:
    data["tax"] = tax.group(1)

with open("extracted_data.json", "w") as f:
    json.dump(data, f, indent=4)

print("JSON data extracted successfully.")