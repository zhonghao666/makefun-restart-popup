import os

ENTRY = "Restart required: we changed things under you, your unsaved work is now a hostage, and 'Later' just means we'll interrupt you again in 10 minutes."
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
print(ENTRY)
