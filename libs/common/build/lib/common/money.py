"""Money helpers. Amounts are integer cents throughout."""

MAX_AMOUNT_CENTS = 1_000_000


def validate_amount(amount_cents: int) -> int:
    if amount_cents <= 0:
        raise ValueError("amount must be positive")
    if amount_cents > MAX_AMOUNT_CENTS:
        raise ValueError("amount exceeds limit")
    return amount_cents


def format_cents(amount_cents: int) -> str:
    return f"{amount_cents // 100}.{amount_cents % 100:02d}"
