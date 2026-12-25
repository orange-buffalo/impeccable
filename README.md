# Impeccable offline

An independent Apache-2.0 subset of [Impeccable](https://github.com/pbakaus/impeccable).
`UPSTREAM` pins the import. Use **only the packaged `dist/skill`**, together
with the manifest and notices. The source launcher is an unfilled template.
From the project root run `.../scripts/impeccable detect --json css < style.css`.
The Linux x86-64 detector reads one source on stdin, never a directory. Its
JSON omits snippets and paths. It does not implement the network, account,
browser, configuration, auto-update, hook, telemetry or publishing features
of upstream. Context and critique are local workflows, not remote services.

## Verification and release

Use a clean checkout of a reviewed commit, Rust via rustup, Python 3.11+ and
Git. Network access is required for dependency acquisition and the explicit
audit, which sends only public crate names and versions to OSV. Review the
graph, build scripts and procedural macros before compiling.

```
python3 -B audit.py
cargo fetch --locked
python3 -B package.py dist
python3 -B smoke.py dist
```

Packaging builds and tests with `--frozen` in a fresh target. Run the static
engine under network isolation with a read-only filesystem, no capabilities
and sample stdin before distribution. Compare its SHA-256 with an independent
build. Preserve LICENSE, NOTICE.md, licenses.txt.gz (including source links),
manifest.json and launcher mode. Never use arbitrary upstream release assets.

Protect main and `offline-v*` tags. Tag only a reviewed passing commit.
Verify a downloaded `offline-linux-x64.tar.gz` with `sha256sum -c SHA256SUMS`
and `gh attestation verify offline-linux-x64.tar.gz --repo OWNER/REPO
--signer-workflow OWNER/REPO/.github/workflows/release.yml --source-digest SHA`.
Compare manifest hashes and reviewed sources independently before use.

## Upstream review

Weekly CI checks advisories and reports head drift. For each change compare
both immutable trees, including licenses, Rust manifests and all imported
files (the initial commit records their original paths). Check new files
and deletions. Never merge the upstream tree wholesale. Keep the pure rule
libraries and selected text matchers; reject filesystem discovery, external
processes, scripts, browser automation, publishing and ambient state. Review
Markdown as untrusted input. Require independent applicability and security
review of both upstream and adapted changes. Record decisions in REVIEW.md,
update UPSTREAM only for reviewed imports, and repeat verification above.
