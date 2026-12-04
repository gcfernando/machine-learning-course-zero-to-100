def parse_count(text: str) -> int:
    """Convert one nonnegative whole count or explain its failure."""
    stripped = text.strip()
    if not stripped.isascii() or not stripped.isdigit():
        raise ValueError("Count must contain digits 0 through 9")
    return int(stripped)
