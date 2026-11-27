
from pathlib import Path
import pandas as pd

ROOT = Path(".")
OUT = ROOT / "mismatch_evidence.txt"

files = [
    "diagnostic_summary.csv",
    "monthly_mismatch_concentration.csv",
    "integrity_checks.csv",
    "mismatching_bars.csv",
    "field_mismatches.csv",
    "constituent_1m_rows.csv",
]

with OUT.open("w", encoding="utf-8") as f:
    for filename in files:
        path = ROOT / filename

        f.write("\n" + "=" * 100 + "\n")
        f.write(f"FILE: {filename}\n")
        f.write("=" * 100 + "\n")

        if not path.exists():
            f.write("FILE NOT FOUND\n")
            continue

        df = pd.read_csv(path)

        f.write(f"Rows: {len(df)}\n")
        f.write(f"Columns: {list(df.columns)}\n\n")

        # Keep all mismatch records, but cap constituent rows
        # only if the file is exceptionally large.
        if filename == "constituent_1m_rows.csv":
            f.write(df.head(5000).to_string(index=False))
            if len(df) > 5000:
                f.write(
                    f"\n\nTRUNCATED: {len(df) - 5000} "
                    "additional rows not shown.\n"
                )
        else:
            f.write(df.to_string(index=False))

        f.write("\n")

print(f"Created: {OUT.resolve()}")
print(f"Size: {OUT.stat().st_size / 1024:.1f} KB")
