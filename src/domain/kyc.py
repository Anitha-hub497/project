from dataclasses import dataclass

@dataclass
class KYCDetails:
    account_holder: str
    account_number: str
    bank_name: str
    ifsc: str
    branch: str
