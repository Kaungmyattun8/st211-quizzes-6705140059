import pytest
from discount import apply_discount

@pytest.mark.parametrize("bad_percentage", [ -1, -50, 101, 200])

def test_invalid_percent_raises(bad_percentage):
    with pytest.raises(ValueError):
        apply_discount(100, bad_percentage)
        