import os
os.makedirs("/output", exist_ok=True)
line = "Being human ships with sleep that reboots you sore, hunger alerts every four hours, and a manual that is just Googling symptoms ★★☆☆☆"
open("/output/entry.txt", "w", encoding="utf-8").write(line)
