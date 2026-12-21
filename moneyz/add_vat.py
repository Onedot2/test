def add_vat(amount: float, rate: float) -> float:
    """Return amount plus VAT at the given rate."""
    return amount * (1 + rate)
