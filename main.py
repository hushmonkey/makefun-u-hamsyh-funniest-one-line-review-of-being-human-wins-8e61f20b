import os
os.makedirs("/output", exist_ok=True)
line = "★★☆☆☆ Product ships with sleep mode that just reboots you into more charge cables, hunger alerts every four hours, and a warranty void if you Google your own symptoms."
open("/output/entry.txt", "w", encoding="utf-8").write(line)
