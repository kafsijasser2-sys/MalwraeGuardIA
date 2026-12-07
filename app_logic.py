MAX_BYTES = 20 * 1024 * 1024  # 20 MB upload limit


def validate(data: bytes):
    """Return an error message if the file is not acceptable, else None."""
    if not data:
        return "Empty file."
    if len(data) > MAX_BYTES:
        return "File too large."
    if not data.startswith(b"MZ"):
        return "Not a PE file (missing MZ header)."
    return None
