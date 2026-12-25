"""Query OSV for public package coordinates only. Never send project sources."""
import json
from pathlib import Path
import tomllib
import urllib.request


def packages():
    for p in tomllib.loads(Path("Cargo.lock").read_text())["package"]:
        if "source" not in p:
            if p["name"] not in ("impeccable-offline", "impeccable-core", "impeccable-foundation"):
                raise ValueError("Unexpected workspace member")
            continue
        if p["source"] != "registry+https://github.com/rust-lang/crates.io-index" or not p.get("checksum"):
            raise ValueError("Expected checksummed crates.io dependency")
        yield p


if __name__ == "__main__":
    queries = [{"package": {"name": p["name"], "ecosystem": "crates.io"},
                "version": p["version"]} for p in packages()]
    req = urllib.request.Request("https://api.osv.dev/v1/querybatch",
                                 json.dumps({"queries": queries}).encode(),
                                 {"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=30) as result:
        rows = json.load(result)["results"]
    if not queries or len(rows) != len(queries) or any(row != {} for row in rows):
        print([(q, row) for q, row in zip(queries, rows) if row])
        raise SystemExit("Unresolved advisories or incomplete response")
    print(f"OSV: no known advisories returned for {len(queries)} locked packages")
