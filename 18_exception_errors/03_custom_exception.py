class InvalidAmountError(Exception):
    """Raised when a transaction amount is zero or negative."""

    pass


def process_payment(amount: float) -> None:
    if amount <= 0:
        raise InvalidAmountError(f"Amount must be positive, got {amount}")
    print(f"Processed ${amount:.2f}")


try:
    process_payment(-25.0)
except InvalidAmountError as e:
    print(f"Payment failed: {e}")
