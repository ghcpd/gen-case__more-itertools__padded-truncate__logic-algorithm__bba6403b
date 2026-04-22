from more_itertools import padded


def test_padded_next_multiple():
    # When input length is already a multiple of n, no extra padding
    result = list(padded([1, 2, 3, 4, 5, 6], n=3, next_multiple=True))
    assert result == [1, 2, 3, 4, 5, 6]
