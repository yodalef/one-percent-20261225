import os

ENTRY = (
    "Plug me in and I'll forget the 3 a.m. symptom searches, the unsent texts, "
    "and the 4,000 cat photos. Let me die and the cloud remembers everything."
)
LIMIT = 159


def main() -> None:
    assert 1 <= len(ENTRY) <= LIMIT, len(ENTRY)
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote {len(ENTRY)} chars (limit {LIMIT})")


if __name__ == "__main__":
    main()
