from src.transform import parse_row, transform_row, validate_row


def test_parse_valid_row():
    result = parse_row("john,25,mumbai")
    assert result["name"] == "john"
    assert result["age"] == "25"
    assert result["city"] == "mumbai"


def test_parse_skips_header():
    result = parse_row("name,age,city")
    assert result is None


def test_transform_uppercases_name():
    row = {"name": "john", "age": "25", "city": "mumbai"}
    result = transform_row(row)
    assert result["name"] == "JOHN"


def test_transform_age_to_int():
    row = {"name": "john", "age": "25", "city": "mumbai"}
    result = transform_row(row)
    assert result["age"] == 25


def test_transform_none_returns_none():
    result = transform_row(None)
    assert result is None


def test_validate_valid_row():
    row = {"name": "JOHN", "age": 25, "city": "mumbai"}
    assert validate_row(row) is True


def test_validate_missing_name():
    row = {"name": "", "age": 25, "city": "mumbai"}
    assert validate_row(row) is False


def test_validate_negative_age():
    row = {"name": "JOHN", "age": -5, "city": "mumbai"}
    assert validate_row(row) is False
