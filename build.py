from pathlib import Path
import shutil
import zipfile

out = Path("dist")
out.mkdir(exist_ok=True)
with zipfile.ZipFile("assets.zip") as archive:
    archive.extractall(out)
shutil.copy2("index.html", out / "index.html")
for pdf in Path(".").glob("*.pdf"):
    shutil.copy2(pdf, out / pdf.name)
js = out / "assets/index-pvOuaALi.js"
s = js.read_text(encoding="utf-8")
s = s.replace("5511952309413", "5511978538122")
s = s.replace('`(${r[1]}) ${r[2]}-${r[3]}`', '`+55 ${r[1]} ${r[2]}-${r[3]}`')
js.write_text(s, encoding="utf-8")
