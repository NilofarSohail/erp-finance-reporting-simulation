import pandas as pd
import numpy as np
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[1]
DATA_DIR = BASE_DIR / "data"
DATA_DIR.mkdir(exist_ok=True)

rng = np.random.default_rng(42)

# ----------------------------
# Mock AP (Accounts Payable)
# ----------------------------
vendors = ["ABC Supplies", "NetLinks IT", "OfficePro", "GreenTech Services", "LogiShip"]
ap_rows = []
for i in range(1, 51):
    vendor = rng.choice(vendors)
    invoice_date = pd.Timestamp("2025-01-01") + pd.Timedelta(days=int(rng.integers(0, 180)))
    invoice_amount = float(rng.integers(100, 2500))
    tax_amount = round(invoice_amount * 0.05, 2)
    total_amount = round(invoice_amount + tax_amount, 2)
    status = rng.choice(["Paid", "Unpaid"], p=[0.7, 0.3])
    ap_rows.append([f"AP{i:04d}", vendor, invoice_date.date(), invoice_amount, tax_amount, total_amount, status])

ap = pd.DataFrame(ap_rows, columns=[
    "invoice_id", "vendor_name", "invoice_date",
    "invoice_amount", "tax_amount", "total_amount", "status"
])

# ----------------------------
# Mock AR (Accounts Receivable)
# ----------------------------
customers = ["Client A", "Client B", "Client C", "Client D", "Client E"]
ar_rows = []
for i in range(1, 41):
    customer = rng.choice(customers)
    receipt_date = pd.Timestamp("2025-01-01") + pd.Timedelta(days=int(rng.integers(0, 180)))
    receipt_amount = float(rng.integers(200, 4000))
    tax_amount = round(receipt_amount * 0.05, 2)
    total_amount = round(receipt_amount + tax_amount, 2)
    ar_rows.append([f"AR{i:04d}", customer, receipt_date.date(), receipt_amount, tax_amount, total_amount])

ar = pd.DataFrame(ar_rows, columns=[
    "receipt_id", "customer_name", "receipt_date",
    "receipt_amount", "tax_amount", "total_amount"
])

# ----------------------------
# Mock GL (General Ledger) - simplified control accounts
# ----------------------------
# We will simulate GL totals that should reconcile with AP + AR totals
ap_total = ap["total_amount"].sum()
ar_total = ar["total_amount"].sum()

gl = pd.DataFrame([
    ["GL0001", "AP Control", ap_total, 0.0, "2025-06-30"],  # debit AP control
    ["GL0002", "Expense", 0.0, ap_total, "2025-06-30"],     # credit expense (simplified)
    ["GL0003", "AR Control", 0.0, ar_total, "2025-06-30"],  # credit AR control
    ["GL0004", "Revenue", ar_total, 0.0, "2025-06-30"],     # debit revenue (simplified)
], columns=["gl_entry_id", "account_name", "debit", "credit", "posting_date"])

# Save CSVs
ap.to_csv(DATA_DIR / "ap_invoices.csv", index=False)
ar.to_csv(DATA_DIR / "ar_receipts.csv", index=False)
gl.to_csv(DATA_DIR / "gl_entries.csv", index=False)

print("✅ Mock ERP data created:")
print(" - data/ap_invoices.csv")
print(" - data/ar_receipts.csv")
print(" - data/gl_entries.csv")
