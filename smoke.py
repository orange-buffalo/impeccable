"""Black-box checks against the staged, standalone skill."""
import gzip
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile


def check(launcher, args, data=b"", *, ok=True):
    result = subprocess.run([launcher, *args], input=data, capture_output=True,
                            timeout=20, env={"IMPECCABLE_BIN": "/bin/false", "PATH": "/missing"})
    if (result.returncode == 0) != ok:
        raise RuntimeError((args, result.returncode, result.stderr[:250]))
    return result.stdout


with tempfile.TemporaryDirectory() as tmp:
    scripts = shutil.copytree(Path(sys.argv[1]) / "skill/scripts", Path(tmp) / "scripts")
    launcher = scripts / "impeccable"
    detect = ["detect", "--json", "css"]
    source = b".private_canary { border-radius:12px; border-bottom:3px solid #d0342c; }"
    result = check(launcher, detect, source)
    if b"private_canary" in result or "border-accent-on-rounded" not in {
            r["rule"] for r in json.loads(result)["findings"]}:
        raise RuntimeError("Expected source-free diagnostic")
    if json.loads(check(launcher, detect, b"p{color:black}"))["findings"]:
        raise RuntimeError("Unexpected finding")
    for args in (["account"], ["live"], ["update"], ["hooks"], ["upload"], ["shot"],
                 ["detect", "--json", "https://example.org"]):
        check(launcher, args, source, ok=False)
    for bad in (b"", b"\xff", b"a" * 524289):
        check(launcher, detect, bad, ok=False)
    (scripts / "engine.gz").write_bytes(gzip.compress(b"untrusted"))
    check(launcher, ["--version"], ok=False)
    (scripts / "engine.gz").unlink()
    check(launcher, ["--version"], ok=False)
