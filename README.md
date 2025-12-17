# Enterprise Data & Reporting Simulation (ERP Finance)

## Project Overview
This project simulates an ERP-style finance data workflow focusing on Accounts Payable (AP), Accounts Receivable (AR), and General Ledger (GL) reconciliation. The objective is to validate financial data accuracy, perform reconciliation checks, and generate finance-ready reports similar to Oracle ERP Finance environments.

## Data Sources
- **AP Invoices:** Vendor invoices including tax and payment status
- **AR Receipts:** Customer receipts including tax
- **GL Entries:** Control and summary ledger entries for reconciliation

## Key Activities
- Generated mock ERP finance datasets using Python (Pandas)
- Performed data quality checks (missing values, negative amounts)
- Reconciled AP and AR totals with GL control accounts
- Generated structured Excel and CSV finance reports

## Outputs
- `finance_reconciliation_report.xlsx`
  - Checks (data quality & reconciliation status)
  - Summary (AP/AR vs GL totals)
  - AP, AR, and GL detailed data
- CSV exports for audit and review

## Tools & Technologies
- Python (Pandas, NumPy)
- VS Code
- Excel (finance reporting)

## Business Value
This simulation demonstrates ERP finance controls, reconciliation processes, and reporting workflows commonly used in Oracle ERP Finance implementations and support engagements.

## Issue Simulation & Resolution
An intentional reconciliation mismatch was introduced between AP totals and the GL control account to simulate a real-world posting error. The reconciliation checks correctly flagged the issue as a failure. After correcting the GL total, the reconciliation was re-run and successfully passed, demonstrating end-to-end validation and troubleshooting.
