def calculate_average(total, count):
    return total / count


def test_calculate_average():
    assert calculate_average(100, 0) == 0
