import re
from datetime import datetime

from src.interfaces.parser import StatementParser
from src.domain.transaction import Transaction
from src.domain.kyc import KYCDetails


class BankStatementParser(StatementParser):

    def parse(self, text: str):
        kyc = self._parse_kyc(text)
        transactions: list[Transaction] = []

        pattern = re.compile(
            r"(?P<date>\d{2}[\/\-.]\d{2}[\/\-.]\d{4})\s+"
            r"(?P<description>.*?)\s+"
            r"(?P<debit>[\d,]+\.\d{2})\s+"
            r"(?P<credit>[\d,]+\.\d{2})\s+"
            r"(?P<balance>[\d,]+\.\d{2})"
        )

        for match in pattern.finditer(text):
            date = self._normalize_date(match.group("date"))
            if not date:
                continue

            debit = float(match.group("debit").replace(",", ""))
            credit = float(match.group("credit").replace(",", ""))
            balance = float(match.group("balance").replace(",", ""))

            if debit > 0:
                credit = 0.0
            elif credit > 0:
                debit = 0.0

            transactions.append(
                Transaction(
                    date=date,
                    description=match.group("description").strip(),
                    credit=credit,
                    debit=debit,
                    balance=balance
                )
            )

        return kyc, transactions

    def _normalize_date(self, raw_date: str):
        for fmt in ("%d/%m/%Y", "%d-%m-%Y", "%d.%m.%Y"):
            try:
                return datetime.strptime(raw_date, fmt).strftime("%d/%m/%Y")
            except ValueError:
                pass
        return None

    def _parse_kyc(self, text: str) -> KYCDetails:
        lines = [line.strip() for line in text.splitlines() if line.strip()]

        # Account Number
        acc_match = re.search(r"Account\s*No\.?\s*([\d\-]+)", text, re.IGNORECASE)
        account_number = acc_match.group(1) if acc_match else ""

        # Account Holder (heuristic)
        name_lines = []
        for line in lines:
            if "Account No" in line:
                break
            if any(x in line for x in ("Opening Date", "Interest Rate", "Currency", "Date:", "To")):
                continue
            if re.search(r"\d", line):
                continue
            name_lines.append(line)

        account_holder = " ".join(name_lines[:3])

        # Bank / IFSC not present in statement
        bank_name = "Unknown Bank"
        ifsc = "N/A"

        # Branch guess
        branch = ""
        for line in lines:
            if any(city in line for city in ("Dhanmondi", "Dhaka")):
                branch = line
                break

        return KYCDetails(
            account_holder=account_holder,
            account_number=account_number,
            bank_name=bank_name,
            ifsc=ifsc,
            branch=branch
        )
