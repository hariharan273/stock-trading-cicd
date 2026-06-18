from performance.latency_check import check_latency

def test_latency():
    assert check_latency() == 'Latency OK'
