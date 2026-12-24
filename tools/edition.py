"""Check the coverage of the public English texts and their mathematical inventory."""
import hashlib
import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
CJK = re.compile(r"[\u3400-\u9fff\uf900-\ufaff]")
MATH = re.compile(r"\$\$[\s\S]*?\$\$|\$[^$\n]+\$")
TEXT = {".md", ".txt", ".py", ".json", ".jsonl", ".csv", ".tsv", ".cff", ".svg",
        ".yaml", ".yml", ".log", ".html", ".tex", ".rst", ".bib", ".css", ".js"}


def read(path):
    return json.loads((ROOT / path).read_text(encoding="utf-8"))


def checksum(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def math_inventory(text):
    expressions = sorted(MATH.findall(text))
    digest = hashlib.sha256("\n".join(expressions).encode()).hexdigest()
    return len(expressions), digest


def check():
    assert __debug__, "Run with assertions enabled."
    for p in ROOT.rglob("*"):
        rel = p.relative_to(ROOT)
        if any(x in {".git", "dist", ".venv", "__pycache__"} for x in rel.parts):
            continue
        assert not CJK.search(str(rel)), rel
        if p.is_file() and (p.suffix in TEXT or p.name in {"SHA256SUMS", "LICENSE", ".gitignore"}):
            assert not CJK.search(p.read_text(encoding="utf-8-sig")), rel

    edition = read("readers/coverage.json")
    docs = edition["documents"]
    paths = {d["path"] for d in docs}
    assert len(docs) == len(paths) == 368
    counts = {"paper": 124, "appendix": 227, "plans": 17}
    assert all(sum(path.startswith(group + "/") for path in paths) == n for group, n in counts.items())
    assert {x["chapter"] for x in read("appendix/catalog.json")} <= paths
    total = 0
    for doc in docs:
        p = ROOT / doc["path"]
        assert p.is_file() and p.resolve().is_relative_to(ROOT), p
        text = p.read_text(encoding="utf-8")
        count, digest = math_inventory(text)
        assert (count, digest) == (doc["expressions"], doc["math_sha256"]), p
        assert len(text.strip()) > 30 and not text.count("$$") % 2, p
        assert re.fullmatch("[0-9a-f]{40}", doc["source_git_blob"]), p
        total += count
    assert total == edition["expressions"]
    print(f"English texts | {len(docs)} research files, {total:,} mathematical expressions")

    catalog = read("history/catalog.json")
    checks = {}
    for line in (ROOT / "history/SHA256SUMS").read_text().splitlines():
        digest, path = line.split("  ", 1)
        checks[path] = digest
    assert len(checks) == len(catalog) == len({v["id"] for v in catalog}) == 49
    assert sum(v["pages"] for v in catalog) == 830
    texts = tables = equations = figures = 0
    for item in catalog:
        rel = item["path"]
        path = ROOT / "history" / rel
        assert path.resolve().is_relative_to(ROOT / "history")
        assert checksum(path) == checks[rel], rel
        assert re.fullmatch("[0-9a-f]{64}", item["source_pdf_sha256"])
        if path.suffix == ".pdf":
            assert checks[rel] == item["source_pdf_sha256"]
            continue
        text = path.read_text(encoding="utf-8")
        assert re.findall(r"^## Page (\d+)$", text, re.M) == [
            str(i + 1) for i in range(item["pages"])], rel
        assert text.count("```text\n") == item["equation_blocks"], rel
        assert len(re.findall(r"^\|(?:---\|)+$", text, re.M)) == item["tables"], rel
        assert text.count("](../figures/") == item["figures"], rel
        texts += 1
        tables += item["tables"]
        equations += item["equation_blocks"]
        figures += item["figures"]
    assert (texts, tables, equations) == (42, 406, 601)
    print(f"Historical papers | 49 texts, 830 pages, {tables} tables, "
          f"{equations} equation blocks, {figures} figures")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled.")
    check()
