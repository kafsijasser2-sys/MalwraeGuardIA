MAX_BYTES = 20 * 1024 * 1024

def validate(data: bytes):
    """Return an error message, or None if the file is acceptable."""
    if not data:
        return "Empty file."
    if len(data) > MAX_BYTES:
        return "File too large."
    if not data.startswith(b"MZ"):
        return "Not a PE file (missing MZ header)."
    return None