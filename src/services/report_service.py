# src/services/report_service.py
import pandas as pd
from typing import List
from src.domain.transaction import Transaction
from src.domain.kyc import KYCDetails

class ReportService:

    def export_csv(self, transactions: List[Transaction], path: str):
        data = [
            {
                "Date": t.date,
                "Description": t.description,
                "Credit": t.credit,
                "Debit": t.debit,
                "Balance": t.balance,
            }
            for t in transactions
        ]
        df = pd.DataFrame(data)
        df.to_csv(path, index=False)

    def print_summary(self, transactions: List[Transaction]):
        total_credit = sum(t.credit for t in transactions)
        total_debit = sum(t.debit for t in transactions)

        print("\n----- TRANSACTION SUMMARY -----")
        print(f"Total Transactions : {len(transactions)}")
        print(f"Total Credit       : {total_credit}")
        print(f"Total Debit        : {total_debit}")

    def print_kyc(self, kyc: KYCDetails):
        print("\n----- KYC DETAILS -----")
        print(f"Account Holder : {kyc.account_holder}")
        print(f"Account Number : {self._mask_account(kyc.account_number)}")
        print(f"Bank Name      : {kyc.bank_name}")
        print(f"IFSC           : {kyc.ifsc}")
        print(f"Branch         : {kyc.branch}")

    def export_kyc_csv(self, kyc: KYCDetails, path: str):
        df = pd.DataFrame([{
            "Account Holder": kyc.account_holder,
            "Account Number": kyc.account_number,
            "Bank Name": kyc.bank_name,
            "IFSC": kyc.ifsc,
            "Branch": kyc.branch
        }])
        df.to_csv(path, index=False)

    def _mask_account(self, acc_no: str) -> str:
        if len(acc_no) <= 4:
            return acc_no
        return "*" * (len(acc_no) - 4) + acc_no[-4:]
