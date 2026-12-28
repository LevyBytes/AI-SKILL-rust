# Project scripts: checks, edits, dependency source, test proof and cleanup

![Rust 1.100 agent skill: Language + Library, Cargo + Clippy, Errors + Unsafe](../../.github/readme-banner.svg)

This subskill of the [Rust 1.100 agent skill](../../README.md) is structured as 9 reference pages for AI coding agents. Scripts will be added as they are developed or contributed.

## Scope

This subskill covers five Python scripts for chores that come back in every Rust project: check rounds, exact edits, a dependency's source, proof that a test guards a fix, and old build output. The scripts run on Python 3.10 or later with its standard library.

[INDEX.md](INDEX.md) is the full catalog.

## Skill Contents

| Page | Covers |
| --- | --- |
| [Check rounds with `rust_check.py`](check-rounds.md) | Format, lints, build, tests and documentation on Windows, Linux and WSL, and finding tests that fail now and then |
| [Exact edits in several files with `apply_edits.py`](exact-text-edits.md) | One change to several places or files whose old text is known exactly |
| [A dependency's source with `crate_source.py`](dependency-source.md) | A dependency's code in the version the project uses: signatures, edge cases and features |
| [Show that a test guards a fix with `revert_check.py`](test-that-guards-a-fix.md) | Running a test against the old code to see it fail |
| [Find old build output with `clean_builds.py`](old-build-output.md) | Finding, measuring and clearing `target` folders: debug, release, any profile, documentation or the incremental caches |
| [Delete build output with `clean_builds.py delete`](build-output-deletion.md) | What the screen shows, stopping with any key and going on, messages, exit status, and how it differs from `cargo clean` |
| [What counts as build output](build-output-parts.md) | What makes a folder a build folder, what each part costs to build again, and why a file stays |
| [Keep Rust build folders small](small-build-folders.md) | Why a `target` folder grows, and sharing one `CARGO_TARGET_DIR` between checkouts |
| [What the scripts need, start and write](what-the-scripts-need-and-touch.md) | Requirements, the programs they start, the files they write, network use and tests |

## Contributing

Contributions follow the parent skill's process, as described in [CONTRIBUTING](../../.github/CONTRIBUTING.md).

## Sources and License

The scripts and pages are written for this skill and read the results that [Cargo](https://doc.rust-lang.org/1.100.1/cargo/) reports. Report errors by opening an issue.

Rust 1.100 Agent Skill is dual-licensed under [MIT](../../LICENSE-MIT) or [Apache-2.0](../../LICENSE-APACHE), at your option.
Copyright (c) 2026 David Levy (LevyBytes) and the Rust 1.100 Agent Skill contributors. Required notices are in [NOTICE](../../NOTICE).

This skill is part of my [Agent Kaizen](https://github.com/LevyBytes/agent-kaizen) skill library, which supports my [SAVMI](https://github.com/LevyBytes/agent-kaizen/blob/HEAD/docs/KAIZEN_SYSTEM.md) framework.
