# Copies the AI-generated kitten picture bundled in this repository to
# /output/entry.png (or $MAKEFUN_OUTPUT_DIR/entry.png). The file holds
# JPEG data, which the gate accepts for entry.png.
import os, shutil

here = os.path.dirname(os.path.abspath(__file__))
out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
shutil.copyfile(os.path.join(here, "kitten.jpg"), os.path.join(out, "entry.png"))
print("entry.png written")
