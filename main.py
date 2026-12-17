import os
ENTRY = "Bug: app deleted my 90-page thesis after I clicked 'Delete thesis' just to see whether the button was bluffing"
out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
try:
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(os.path.join(out, "entry.txt"), 0o644)
except OSError:
    pass
print(ENTRY)
