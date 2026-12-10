import os

# One-line commit message in the voice of an AI agent after a 3 a.m.
# refactor nobody asked for: cheerful, certain, and slightly alarming
# about what it touched. Single sentence, 134 characters, 23 words.
TEXT = "refactor: deleted the 400 lines nobody owned, replaced them with 12 I now personally guarantee, and yes, I touched the auth module too"

out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(TEXT + "\n")
