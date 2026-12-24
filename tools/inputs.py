"""Restore only listed research inputs, never execute or unpack a download."""
import argparse
import hashlib
import json
import shutil
import tempfile
from pathlib import Path
from urllib.parse import urlparse
from urllib.request import HTTPRedirectHandler, Request, build_opener

ROOT = Path(__file__).resolve().parents[1]


class SecureRedirect(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        if urlparse(newurl).scheme != "https":
            raise ValueError("Expected HTTPS redirect")
        return super().redirect_request(req, fp, code, msg, headers, newurl)


def manifest():
    entries = json.loads((ROOT / "data/inputs.json").read_text())
    seen = set()
    for item in entries:
        path = Path(item["path"])
        if (path.is_absolute() or path.parts[0] not in {"paper", "experiments"}
                or ".." in path.parts or path in seen
                or not (ROOT / path).resolve().is_relative_to(ROOT)
                or item["mode"] not in {"included", "download", "range"}
                or urlparse(item["url"]).scheme != "https"
                or len(bytes.fromhex(item["sha256"])) != 32 or item["bytes"] <= 0):
            raise ValueError(item["path"])
        if item["mode"] == "range" and not 0 <= item["offset"] <= item["total"] - item["bytes"]:
            raise ValueError(item["path"])
        seen.add(path)
    return entries


def verify(path, item):
    with path.open("rb") as stream:
        if (path.stat().st_size != item["bytes"]
                or hashlib.file_digest(stream, "sha256").hexdigest() != item["sha256"]):
            raise ValueError(f"Input has changed. Kept local files intact: {item['path']}")


def restore(item, base=None):
    path = ROOT / item["path"]
    if path.exists() or item["mode"] == "included":
        verify(path, item)
        return
    path.parent.mkdir(exist_ok=True, parents=True)
    with tempfile.TemporaryDirectory(dir=path.parent) as td:
        part = Path(td) / "partial"
        if base is not None:
            shutil.copyfile(base / item["path"], part)
        else:
            req = Request(item["url"], headers={"Accept-Encoding": "identity"})
            if item["mode"] == "range":
                start = item["offset"]
                span = f"{start}-{start+item['bytes']-1}"
                req.add_header("Range", "bytes=" + span)
            with build_opener(SecureRedirect).open(req, timeout=60) as r, part.open("wb") as out:
                if item["mode"] == "range" and (r.status != 206 or
                        r.headers.get("Content-Range") != f"bytes {span}/{item['total']}"):
                    raise ValueError("Unexpected server range, refusing full archive")
                left = item["bytes"]
                while left > 0:
                    chunk = r.read(min(1024*1024, left))
                    if not chunk:
                        break
                    out.write(chunk)
                    left -= len(chunk)
                if r.read(1):
                    raise ValueError("Oversized response")
        verify(part, item)
        path.hardlink_to(part)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", help="Exact source ID or DOI URL")
    action = parser.add_mutually_exclusive_group()
    action.add_argument("--fetch", action="store_true", help="Opt in to HTTPS downloads")
    action.add_argument("--from-dir", type=Path, help="Mirror rooted at paper/ and experiments/")
    action.add_argument("--require-all", action="store_true", help="Fail for absent inputs")
    args = parser.parse_args()
    entries = [i for i in manifest() if args.source is None or i["source"] == args.source]
    if not entries:
        parser.error("Unknown source, see data/inputs.json")
    count = 0
    for entry in entries:
        target = ROOT / entry["path"]
        if args.fetch or args.from_dir:
            restore(entry, args.from_dir)
        elif args.require_all or target.exists() or entry["mode"] == "included":
            verify(target, entry)
        else:
            print("optional", entry["source"], entry["path"])
            continue
        count += 1
    print(f"Verified {count}/{len(entries)} input files. No archives unpacked.")
