from market_data.market_feed import get_stock_price

def test_price():
    assert get_stock_price() == 250.75
