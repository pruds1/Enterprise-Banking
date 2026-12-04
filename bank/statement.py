def statement(ledger, account_id: str) -> list:
    rows = []
    running = 0.0
    for entry in ledger.entries:
        for line in entry.lines:
            if line.account_id != account_id:
                continue
            signed = line.amount if line.side == "credit" else -line.amount
            running += signed
            rows.append({
                "entry_id": entry.entry_id,
                "memo": entry.memo,
                "side": line.side,
                "amount": line.amount,
                "balance": running,
            })
    return rows
