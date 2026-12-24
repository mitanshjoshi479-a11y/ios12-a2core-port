from pathlib import Path
import sys

required = [
    Path("docs/hardware-inventory-template.md"),
    Path("docs/a2corelte-upstream-findings.md"),
    Path("docs/source-review-checklist.md"),
]
missing = [str(p) for p in required if not p.is_file() or p.stat().st_size == 0]
if missing:
    print("Missing or empty required files:")
    print("\n".join(f" - {p}" for p in missing))
    sys.exit(1)

inventory = required[0].read_text(encoding="utf-8")
findings = required[1].read_text(encoding="utf-8")
for heading in ("## Device identity", "## Boot and board", "## Display", "## Touchscreen", "## Storage and power"):
    if heading not in inventory:
        print(f"Missing expected section: {heading}")
        sys.exit(1)

for evidence in ("syna,rmi4-i2c", "0x4b", "i2c6", "0x67000000", "540 × 960"):
    if evidence not in findings:
        print(f"Expected upstream evidence missing from findings: {evidence}")
        sys.exit(1)

print("Hardware research documents passed structural checks.")
print("Note: this workflow validates checked-in research notes; it does not probe the phone, compile XNU, or verify the exact SM-A260G board.")
