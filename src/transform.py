def parse_row(line: str):
    """Parse a CSV line into a dictionary."""
    line = line.strip()
    parts = [p.strip() for p in line.split(",")]

    # skip header row
    if parts[0].lower() == "name":
        return None

    return {
        "name": parts[0],
        "age": parts[1],
        "city": parts[2]
    }


def transform_row(row: dict):
    """Clean and transform a parsed row."""
    if row is None:
        return None

    return {
        "name": row["name"].upper(),
        "age": int(row["age"]) if row["age"] else None,
        "city": row["city"].strip()
    }
