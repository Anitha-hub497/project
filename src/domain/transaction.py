from typing import Union


class Transaction:
    """
    Represents a single bank transaction with explicit Credit and Debit values.
    """

    def __init__(
        self,
        date: str,
        description: str,
        credit: Union[int, float],
        debit: Union[int, float],
        balance: Union[int, float]
    ):
        self.date = date
        self.description = description
        self.credit = float(credit)
        self.debit = float(debit)
        self.balance = float(balance)

    def __repr__(self):
        return (
            f"Transaction(date={self.date}, "
            f"description='{self.description}', "
            f"credit={self.credit}, "
            f"debit={self.debit}, "
            f"balance={self.balance})"
        )
