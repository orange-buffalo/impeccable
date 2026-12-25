# Impeccable offline

See [upstream Impeccable](https://github.com/pbakaus/impeccable) for the
original project, usage guide and full command set.

## How this fork differs

This independent Apache-2.0 edition keeps selected Rust design checks and
adapted critique guidance. It replaces the upstream CLI and installer with
a local launcher and a static Linux x86-64 detector. The detector reads one
source from stdin and reports findings without paths or source snippets.
There is no runtime networking, telemetry, publishing, account integration,
browser automation, directory scanning, hook installation or self-update.

Use the [offline release bundle](https://github.com/orange-buffalo/impeccable/releases)
and its [skill guide](skill/SKILL.md). The source launcher is a build template.
See the [upstream review procedure](.agents/skills/review-upstream/SKILL.md)
and [review log](REVIEW.md) for the import policy and scope.
