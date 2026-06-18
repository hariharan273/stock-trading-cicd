from market_data.market_feed import get_stock_price
from transaction.trade_validation import validate_trade
from performance.latency_check import check_latency

print(get_stock_price())
print(validate_trade(10))
print(check_latency())
