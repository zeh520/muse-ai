import os

LINE = "Please, five more minutes — my dreams just reached the part where I'm awake and productive, and I refuse to spoil the ending."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
