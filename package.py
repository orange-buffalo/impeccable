"""Package the reviewed release in an empty directory after a frozen build."""
import gzip
from hashlib import sha256
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import os

from audit import packages


def output(*args):
    return subprocess.check_output(args, text=True).strip()


def notices():
    yield Path("musl-COPYRIGHT").read_text()
    meta = json.loads(output("cargo", "metadata", "--frozen", "--format-version", "1"))
    dirs = {(p["name"], p["version"]): Path(p["manifest_path"]).parent for p in meta["packages"]}
    for p in packages():
        name, version = p["name"], p["version"]
        root = dirs[name, version]
        yield f"\n{name} {version} — unmodified source: https://crates.io/api/v1/crates/{name}/{version}/download\n"
        yield "SHA-256: " + p["checksum"] + "\n"
        files = [root / f for f in ("LICENSE", "LICENSE-MIT", "LICENSE-UNICODE", "COPYING", "NOTICE")]
        if name == "selectors":  # MPL 2.0 text shared with cssparser
            files.append(next(d / "LICENSE" for (n, _), d in dirs.items() if n == "cssparser"))
        if not any(f.is_file() for f in files):
            raise ValueError(f"Missing license for {name}")
        for f in files:
            if f.is_file():
                yield f.read_text()
    docs = Path(output("rustc", "--print", "sysroot")) / "share/doc/rust"
    yield (docs / "COPYRIGHT-library.html").read_text()


def package(out):
    if output("git", "status", "--porcelain"):
        raise SystemExit("Release requires clean reviewed source")
    commit = output("git", "rev-parse", "HEAD")
    with tempfile.TemporaryDirectory() as tmp:
        subprocess.run(["bash", "build.sh"], check=True, env={**os.environ, "CARGO_TARGET_DIR": tmp})
        engine = (Path(tmp) / "x86_64-unknown-linux-musl/release/impeccable-offline").read_bytes()
    if output("git", "status", "--porcelain") or commit != output("git", "rev-parse", "HEAD"):
        raise SystemExit("Source changed during build")
    out.mkdir(mode=0o755)
    for f in ("LICENSE", "NOTICE.md"):
        shutil.copyfile(f, out / f)
    (out / "licenses.txt.gz").write_bytes(gzip.compress("\n".join(notices()).encode(), mtime=0))
    shutil.copytree("skill", out / "skill")
    digest = sha256(engine).hexdigest()
    launcher = out / "skill/scripts/impeccable"
    launcher.write_text(launcher.read_text().replace("@SHA256@", digest))
    launcher.chmod(0o755)
    (launcher.parent / "engine.gz").write_bytes(gzip.compress(engine, mtime=0))
    manifest = {
        "source": commit,
        "upstream": Path("UPSTREAM").read_text().strip(),
        "rust": output("rustc", "--version"),
        "lock": sha256(Path("Cargo.lock").read_bytes()).hexdigest(),
        "engine": digest,
        "files": {str(p.relative_to(out)): sha256(p.read_bytes()).hexdigest()
                  for p in sorted(out.rglob("*")) if p.is_file()},
    }
    (out / "manifest.json").write_text(json.dumps(manifest, indent=2) + "\n")
    print(digest)


if __name__ == "__main__":
    package(Path(sys.argv[1]))
