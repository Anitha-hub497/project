# tests/test_integration.py
import os
import sys
from pathlib import Path

# Ensure project root is in sys.path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

import pytest
from src.infrastructure.file_reader import FileReader
from src.services.report_service import ReportService
from src.domain.transaction import Transaction

def test_integration(tmp_path):
    # 1️⃣ Create a sample statement file
    file_path = tmp_path / "sample_statement.txt"
    file_path.write_text(
        "2025-12-24,Transaction1,1000,,1000\n"
        "2025-12-24,Transaction2,,500,500\n"
        "2025-12-24,Transaction3,200,,700"
    )

    # 2️⃣ Read the file
    reader = FileReader()
    text = reader.read(str(file_path))

    # 3️⃣ Parse the text into Transaction objects
    transactions = []
    for line in text.splitlines():
        date, description, credit, debit, balance = line.split(",")
        transactions.append(
            Transaction(
                date=date,
                description=description,
                credit=float(credit) if credit else 0,
                debit=float(debit) if debit else 0,
                balance=float(balance)
            )
        )

    # 4️⃣ Generate report using current ReportService
    report_service = ReportService()
    # Use print_summary (instead of generate_report)
    report_service.print_summary(transactions)

    # 5️⃣ Optional: export CSV to tmp_path
    csv_path = tmp_path / "report.csv"
    report_service.export_csv(transactions, str(csv_path))

    # 6️⃣ Assertions
    assert len(transactions) == 3
    assert csv_path.exists()
    csv_content = csv_path.read_text()
    assert "Transaction1" in csv_content
    assert "Transaction2" in csv_content
    assert "Transaction3" in csv_content
