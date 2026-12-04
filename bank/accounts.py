class AccountBook:
    def __init__(self):
        self.accounts = {}

    def open_account(self, account_id: str, owner: str, currency: str = "USD") -> dict:
        if account_id in self.accounts:
            raise ValueError("Account already exists")
        record = {"account_id": account_id, "owner": owner, "currency": currency, "status": "open"}
        self.accounts[account_id] = record
        return record

    def freeze(self, account_id: str) -> dict:
        self.accounts[account_id]["status"] = "frozen"
        return self.accounts[account_id]

    def require_open(self, account_id: str) -> dict:
        record = self.accounts[account_id]
        if record["status"] != "open":
            raise ValueError("Account is not open")
        return record
