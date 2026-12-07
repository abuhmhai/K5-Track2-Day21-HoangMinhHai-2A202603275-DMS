import re, sys, zipfile, pathlib, shutil
PAT = re.compile(r"<(username|email|first_name|last_name)>[^<]*</\1>")
for zp in sorted(pathlib.Path(sys.argv[1]).glob("*.zip")):
    tmp = zp.with_suffix(".tmp")
    changed = 0
    with zipfile.ZipFile(zp) as zin, zipfile.ZipFile(tmp, "w", zipfile.ZIP_DEFLATED) as zout:
        for item in zin.infolist():
            data = zin.read(item.filename)
            if item.filename.endswith(".xml"):
                text = data.decode("utf-8")
                text, n = PAT.subn(lambda m: f"<{m.group(1)}></{m.group(1)}>", text)
                changed += n
                data = text.encode("utf-8")
            zout.writestr(item, data)
    shutil.move(tmp, zp)
    print(f"{zp.name}: xoa {changed} truong ca nhan")
