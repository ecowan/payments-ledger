from ledger.ledger import Ledger


def test_balance_nets_entries():
    lg = Ledger()
    lg.post("acct:1", 500)
    lg.post("acct:1", -200)
    assert lg.balance("acct:1") == 300


def test_isolated_accounts():
    lg = Ledger()
    lg.post("acct:1", 100)
    lg.post("acct:2", 999)
    assert lg.balance("acct:1") == 100
