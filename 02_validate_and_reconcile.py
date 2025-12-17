import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[1]
DATA_DIR = BASE_DIR / "data"
OUT_DIR = BASE_DIR / "outputs"
OUT_DIR.mkdir(exist_ok=True)

# Load data
ap = pd.read_csv(DATA_DIR / "ap_invoices.csv")
ar = pd.read_csv(DATA_DIR / "ar_receipts.csv")
gl = pd.read_csv(DATA_DIR / "gl_entries.csv")

# ----------------------------
# 1) Basic data quality checks
# ----------------------------
checks = []

def add_check(name, status, details=""):
    checks.append({"check": name, "status": status, "details": details})

# Missing values
add_check("AP missing values", "PASS" if ap.isna().sum().sum() == 0 else "FAIL", str(ap.isna().sum().to_dict()))
add_check("AR missing values", "PASS" if ar.isna().sum().sum() == 0 else "FAIL", str(ar.isna().sum().to_dict()))
add_check("GL missing values", "PASS" if gl.isna().sum().sum() == 0 else "FAIL", str(gl.isna().sum().to_dict()))

# Negative amounts
add_check("AP negative totals", "PASS" if (ap["total_amount"] < 0).sum() == 0 else "FAIL",
          f"count={(ap['total_amount'] < 0).sum()}")
add_check("AR negative totals", "PASS" if (ar["total_amount"] < 0).sum() == 0 else "FAIL",
          f"count={(ar['total_amount'] < 0).sum()}")

# ----------------------------
# 2) Finance reconciliation checks
# ----------------------------
ap_total = ap["total_amount"].sum()
ar_total = ar["total_amount"].sum()

# Pull GL control totals (simple example)
gl_ap_control_debit = gl.loc[gl["account_name"].eq("AP Control"), "debit"].sum()
gl_ar_control_credit = gl.loc[gl["account_name"].eq("AR Control"), "credit"].sum()

tolerance = 0.01  # cents tolerance

ap_diff = round(ap_total - gl_ap_control_debit, 2)
ar_diff = round(ar_total - gl_ar_control_credit, 2)

add_check("AP vs GL (AP Control) reconciliation",
          "PASS" if abs(ap_diff) <= tolerance else "FAIL",
          f"AP total={ap_total:.2f}, GL AP Control debit={gl_ap_control_debit:.2f}, diff={ap_diff:.2f}")

add_check("AR vs GL (AR Control) reconciliation",
          "PASS" if abs(ar_diff) <= tolerance else "FAIL",
          f"AR total={ar_total:.2f}, GL AR Control credit={gl_ar_control_credit:.2f}, diff={ar_diff:.2f}")

# ----------------------------
# 3) Output reports
# ----------------------------
checks_df = pd.DataFrame(checks)

summary = pd.DataFrame([{
    "ap_total": round(ap_total, 2),
    "ar_total": round(ar_total, 2),
    "gl_ap_control_debit": round(gl_ap_control_debit, 2),
    "gl_ar_control_credit": round(gl_ar_control_credit, 2),
    "ap_diff": ap_diff,
    "ar_diff": ar_diff
}])

# Save CSV outputs
checks_df.to_csv(OUT_DIR / "data_quality_checks.csv", index=False)
summary.to_csv(OUT_DIR / "reconciliation_summary.csv", index=False)

# Save Excel (nice for sharing)
with pd.ExcelWriter(OUT_DIR / "finance_reconciliation_report.xlsx") as writer:
    checks_df.to_excel(writer, sheet_name="Checks", index=False)
    summary.to_excel(writer, sheet_name="Summary", index=False)
    ap.to_excel(writer, sheet_name="AP_Invoices", index=False)
    ar.to_excel(writer, sheet_name="AR_Receipts", index=False)
    gl.to_excel(writer, sheet_name="GL_Entries", index=False)

print("✅ Reconciliation complete. Outputs created in /outputs:")
print(" - outputs/data_quality_checks.csv")
print(" - outputs/reconciliation_summary.csv")
print(" - outputs/finance_reconciliation_report.xlsx")
