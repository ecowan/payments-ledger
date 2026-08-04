from datetime import datetime
from pydantic import BaseModel


class Entry(BaseModel):
    account: str
    amount: int  # cents
    ts: datetime = None

    class Config:
        # pydantic v1 style config
        allow_mutation = False


class Ledger:
    def __init__(self):
        self._entries = []

    def post(self, account, amount):
        # utcnow() is deprecated on 3.12+ and slated for removal — real upgrade work
        entry = Entry(account=account, amount=amount, ts=datetime.utcnow())
        self._entries.append(entry)
        return entry

    def balance(self, account):
        return sum(e.amount for e in self._entries if e.account == account)
