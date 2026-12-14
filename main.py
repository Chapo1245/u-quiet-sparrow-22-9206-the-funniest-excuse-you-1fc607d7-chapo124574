import os

LINE = 'I set my alarm to my boss saying "quick call?" My brain hit decline and rolled over.'

assert 1 <= len(LINE) <= 120 and "\n" not in LINE and LINE.strip()

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
