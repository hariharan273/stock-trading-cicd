from transaction.trade_validation import validate_trade

def test_trade():
    assert validate_trade(10) == True
