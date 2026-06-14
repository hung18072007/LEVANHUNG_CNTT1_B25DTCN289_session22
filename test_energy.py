from energy_monitor import calculate_energy_financials

def test_case_under_threshold():
    devices = [{'id': 'M01', 'old_index': 1000, 'new_index': 5000}]
    total, discount, cost = calculate_energy_financials(devices)
    assert total == 4000
    assert discount == 0
    assert cost == 12000000
    print("-> Ca kiểm thử 1 (Dưới mốc): ĐẠT (PASS)")

def test_case_at_threshold():
    devices = [{'id': 'M01', 'old_index': 0, 'new_index': 50000}]
    total, discount, cost = calculate_energy_financials(devices)
    assert total == 50000
    assert discount == 3
    assert cost == 145500000
    print("-> Ca kiểm thử 2 (Đúng mốc): ĐẠT (PASS)")

def test_case_over_threshold():
    devices = [
        {'id': 'M01', 'old_index': 1200, 'new_index': 4500},
        {'id': 'M02', 'old_index': 2300, 'new_index': 59000}
    ]
    total, discount, cost = calculate_energy_financials(devices)
    assert total == 60000
    assert discount == 3
    assert cost == 174600000
    print("-> Ca kiểm thử 3 (Vượt mốc): ĐẠT (PASS)")

test_case_under_threshold()
test_case_at_threshold()
test_case_over_threshold()