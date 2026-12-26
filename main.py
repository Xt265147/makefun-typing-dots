from pathlib import Path

line = (
    "He typed for so long I reheated my tea twice; the final message "
    "was silence, which at least matched the temperature."
)
out = Path("/output/entry.txt")
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(line + "\n", encoding="utf-8")
