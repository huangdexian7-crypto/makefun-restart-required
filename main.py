import os

LINE = 'Good news: we fixed the bug. Bad news: the fix is asleep until you restart, and it dreams in update notes.'

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
print(LINE)
