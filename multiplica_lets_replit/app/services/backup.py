import os, zipfile, datetime

def gerar_backup_zip() -> str:
    ts = datetime.datetime.now().strftime("%Y-%m-%d_%H%M%S")
    out_path = f"data/backup_{ts}.zip"
    with zipfile.ZipFile(out_path, "w", zipfile.ZIP_DEFLATED) as z:
        if os.path.exists("data/app.db"):
            z.write("data/app.db", arcname="app.db")
        base = "data/uploads"
        for root, _, files in os.walk(base):
            for f in files:
                p = os.path.join(root, f)
                z.write(p, arcname=p.replace("data/",""))
    return out_path
