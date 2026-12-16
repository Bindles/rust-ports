import base64
import io
import sys
import tarfile
from pathlib import Path

SRC = Path(sys.argv[1]) / "crates"
SLUGS = ["carrierwave", "doorkeeper", "omniauth", "public-activity", "vcr"]


def reset(info):
    info.uid = 0
    info.gid = 0
    info.uname = ""
    info.gname = ""
    info.mtime = 0
    return info


for slug in SLUGS:
    buf = io.BytesIO()
    with tarfile.open(fileobj=buf, mode="w:gz", format=tarfile.GNU_FORMAT) as tar:
        tar.add(SRC / slug, arcname=slug, filter=reset)
    out = Path("public/packages") / f"{slug}.tar.gz.base64.txt"
    out.write_text(base64.encodebytes(buf.getvalue()).decode("ascii"), encoding="ascii")
    print("rebuilt", slug)
