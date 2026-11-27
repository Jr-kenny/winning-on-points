from pathlib import Path

ENTRY = "I keep rehearsing arguments in the shower, and somehow the shampoo bottle is winning on points."
OUTPUT_PATH = Path("/output/entry.txt")
EM_DASH = "\u2014"


def validate_entry(text: str) -> bytes:
    if not 1 <= len(text) <= 200:
        raise ValueError("Entry must be between 1 and 200 characters.")
    if not text.strip():
        raise ValueError("Entry must not be only whitespace.")
    if text != text.strip():
        raise ValueError("Entry must not start or end with whitespace.")
    if "\n" in text or "\r" in text or "\t" in text:
        raise ValueError("Entry must be a single line with plain spaces.")
    if any(ord(char) < 32 or ord(char) == 127 for char in text):
        raise ValueError("Entry must not contain control characters.")
    if "  " in text:
        raise ValueError("Entry must not contain double spaces.")
    if EM_DASH in text:
        raise ValueError("Entry must not contain an em dash.")
    data = text.encode("utf-8")
    if data.decode("utf-8") != text:
        raise ValueError("Entry failed the UTF-8 round trip.")
    if data.endswith(b"\n") or data.endswith(b"\r"):
        raise ValueError("Entry bytes must not end with a newline.")
    return data


def validate_written_file(expected: bytes) -> None:
    written = OUTPUT_PATH.read_bytes()
    if written != expected:
        raise ValueError("Written entry bytes do not match the validated entry.")
    decoded = written.decode("utf-8")
    validate_entry(decoded)
    if decoded.encode("utf-8") != written:
        raise ValueError("Written entry failed the UTF-8 readback round trip.")


def main() -> None:
    data = validate_entry(ENTRY)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_bytes(data)
    validate_written_file(data)
    print(f"Wrote and verified {len(ENTRY)} characters in {OUTPUT_PATH}.")


if __name__ == "__main__":
    main()
