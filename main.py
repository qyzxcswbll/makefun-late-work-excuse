import os
line="Sorry I'm late — my bed made a counteroffer: five more minutes, zero meetings, and honestly, the benefits were better."
print(line, flush=True)
os.makedirs("/output", exist_ok=True)
open("/output/entry.txt", "w").write(line + "\n")
