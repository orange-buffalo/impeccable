# Import decisions

2026-12-25 — `46fe6de8d5e75961bf8c950f2b6126ca9044c7a6`, GitHub verified.
Matched imported blobs to Git tree. Kept foundation/core, four text detector
modules and two design references. Removed filesystem and design-system
discovery, replaced the CLI and adapted guidance. No upstream executable,
browser script, plugin or skill launcher. Reviewed build-script entry points,
source I/O and license metadata. Updated serde_json to 1.0.157 for
RUSTSEC-2026-0649, 0650 and 0659; OSV returned no advisories for the resulting
45 registry packages. This is a scoped review, not a line-by-line audit of
all transitive code. Independent reviews identified stale build provenance,
scoring, accessibility and missing evidence issues; packaging now rebuilds
from clean source and the playbooks document the reduced scope.

2026-12-25 — Integrated fork history through `baf94cc174f06237455ae511b7c0fff5ee38390f`
without taking its tree, workflows or release tooling. Of the selected paths
only version metadata changed. Retained the reviewed import in `UPSTREAM`.
