"""Inline photos as data URLs: python3 build.py looks.src.html looks.html"""
import base64, pathlib, re, sys
here = pathlib.Path(__file__).resolve().parent
imgdir = pathlib.Path(sys.argv[3]) if len(sys.argv) > 3 else here.parent / "assets"
src = (here / sys.argv[1]).read_text()
def sub(m):
    data = (imgdir / f"{m.group(1)}.jpg").read_bytes()
    return "data:image/jpeg;base64," + base64.b64encode(data).decode()
(here / sys.argv[2]).write_text(re.sub(r"\{\{img:([\w-]+)\}\}", sub, src))
print("built", sys.argv[2])
