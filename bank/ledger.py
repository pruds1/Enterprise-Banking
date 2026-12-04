from dataclasses import dataclass, field

@dataclass
class Line:
    account_id: str
    amount: float
    side: str

@dataclass
class Entry:
    entry_id: str
    memo: str
    lines: list = field(default_factory=list)

class Ledger:
    def __init__(self):
        self.entries = []

    def post(self, entry_id: str, memo: str, debit_account: str, credit_account: str, amount: float) -> Entry:
        if amount <= 0:
            raise ValueError("Amount must be positive")
        if debit_account == credit_account:
            raise ValueError("Debit and credit accounts must differ")
        entry = Entry(entry_id, memo, [
            Line(debit_account, amount, "debit"),
            Line(credit_account, amount, "credit"),
        ])
        self.entries.append(entry)
        return entry

    def balance(self, account_id: str) -> float:
        total = 0.0
        for entry in self.entries:
            for line in entry.lines:
                if line.account_id != account_id:
                    continue
                total += line.amount if line.side == "credit" else -line.amount
        return total

    def transfer(self, entry_id: str, source: str, destination: str, amount: float) -> Entry:
        return self.post(entry_id, "transfer", source, destination, amount)
