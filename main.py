import os

# One-line SOL lowest-price call for the next 24h. Deterministic: the
# same fixed line is written and printed on every run (no network, no clock).
ENTRY = "$57.50 — SOL breaks below the $58.58 24h low as the 17% weekly slide continues and sellers stay in control."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)

if __name__ == "__main__":
    main()
