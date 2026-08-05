from datetime import UTC, datetime

from pydantic import BaseModel, ConfigDict


class Entry(BaseModel):
    model_config = ConfigDict(frozen=True)

    account: str
    amount: int  # cents
    ts: datetime | None = None


class Ledger:
    def __init__(self):
        self._entries = []

    def post(self, account, amount):
        entry = Entry(account=account, amount=amount, ts=datetime.now(UTC))
        self._entries.append(entry)
        return entry

    def balance(self, account):
        return sum(e.amount for e in self._entries if e.account == account)
