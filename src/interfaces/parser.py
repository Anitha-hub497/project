from abc import ABC, abstractmethod

from src.domain.transaction import Transaction
from src.domain.kyc import KYCDetails


class StatementParser(ABC):

    @abstractmethod
    def parse(self, text: str) -> tuple[KYCDetails, list[Transaction]]:
        pass
