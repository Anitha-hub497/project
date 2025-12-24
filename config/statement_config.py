"""
Configuration file for column name normalization.
Different banks use different column headers.
This config maps them to a standard format.
"""

COLUMN_ALIASES = {
    "DATE": ["Date", "Dated", "Dt", "dt"],
    "DESCRIPTION": ["Description", "Narration", "Particulars"],
    "CREDIT": ["Credit", "Cr", "Deposit"],
    "DEBIT": ["Debit", "Dr", "Withdrawal"],
    "BALANCE": ["Balance", "Bal"]
}
