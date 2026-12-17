# File Reading

from pathlib import Path
p=Path("sample.txt")
if p.exists(): print(p.read_text(encoding="utf-8"))
else: print("Run file writing first.")
