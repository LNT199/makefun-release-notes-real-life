import os

ENTRY = "v4.2.0: Unread emails down from 12,847 to 12,846. Opened one, replied to none, then marked 12,846 as read by accident (BUG-1904)."

print(ENTRY)

output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(output_dir, exist_ok=True)
with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(ENTRY)
