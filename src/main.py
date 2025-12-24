from src.infrastructure.file_reader import FileReader
from src.services.statement_parser import BankStatementParser
from src.services.report_service import ReportService


def main():
    reader = FileReader()
    parser = BankStatementParser()
    report = ReportService()

    text = reader.read("data/raw/statement.txt")

    # ✅ FIX: unpack KYC + transactions
    kyc, transactions = parser.parse(text)

    # ✅ Print & export KYC
    report.print_kyc(kyc)
    report.export_kyc_csv(kyc, "data/processed/kyc.csv")

    # ✅ Existing transaction reports
    report.export_csv(transactions, "data/processed/transactions.csv")
    report.print_summary(transactions)


if __name__ == "__main__":
    main()
