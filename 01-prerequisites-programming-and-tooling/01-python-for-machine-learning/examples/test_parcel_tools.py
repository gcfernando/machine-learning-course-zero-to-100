import pytest
from parcel_tools import parse_count

def test_recorded_count_and_surrounding_spaces():
    assert parse_count(" 4 ") == 4
    assert parse_count("0") == 0

def test_invalid_text_and_negative_count():
    for text in ["many", "-1", "", "3.5"]:
        with pytest.raises(ValueError):
            parse_count(text)
