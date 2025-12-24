"""
Configuration file for standardizing bank statement column names.

Different banks use different words for the same meaning.
This config maps all variations to one standard name.
"""

COLUMN_ALIASES = {
    "DATE": [
        "Date",
        "Dated",
        "Dt",
        "dt"
    ],

    "DESCRIPTION": [
        "Description",
        "Narration",
        "Particulars",
        "Details"
    ],

    "CREDIT": [
        "Credit",
        "Cr",
        "CR",
        "Deposit"
    ],

    "DEBIT": [
        "Debit",
        "Dr",
        "DR",
        "Withdrawal"
    ],

    "BALANCE": [
        "Balance",
        "Bal",
        "Closing Balance"
    ]
}
