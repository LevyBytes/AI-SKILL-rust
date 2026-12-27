# Project scripts: checks, edits, dependency source, test proof and cleanup

Part of the [Rust 1.100 agent skill](../../README.md), this subskill gives Claude Code, Codex and other coding agents five Python scripts for chores that come back in every Rust project. They need Python 3.10 or newer and nothing else to install. Its catalog is [INDEX.md](INDEX.md); it installs with the parent skill, as described in [Install](../../README.md#install).

## What's inside

| Page | Used when |
| --- | --- |
| [Check rounds with `rust_check.py`](check-rounds.md) | Checking a project's format, lints, build, tests or documentation, on Windows, Linux or in WSL, or when finding a test that fails now and then. |
| [Exact edits in several files with `apply_edits.py`](exact-text-edits.md) | One change touches several places or files and each old text is known exactly. |
| [A dependency's source with `crate_source.py`](dependency-source.md) | The answer is in a dependency's code: a signature, an edge case or a feature, in the version the project uses. |
| [Show that a test guards a fix with `revert_check.py`](test-that-guards-a-fix.md) | A fix has a test and it is not shown yet that the test fails without the fix. |
| [Find old build output with `clean_builds.py`](old-build-output.md) | Rust build folders fill the disk, or when old `target` folders should be found, measured and cleared: debug, release, any profile, documentation or only the incremental caches. |
| [Delete build output with `clean_builds.py delete` and stop it with any key](build-output-deletion.md) | Deleting the build output that was listed: what the screen shows, stopping and going on, messages, exit status, or how it differs from `cargo clean`. |
| [What `clean_builds.py` takes for build output, and what it leaves alone](build-output-parts.md) | Checking what makes a folder a build folder, what each part of it is and costs to build again, or why a file stayed. |
| [Keep Rust build folders small](small-build-folders.md) | A `target` folder grows too fast, or before several checkouts share one `CARGO_TARGET_DIR`. |
| [What the project scripts need, start and write](what-the-scripts-need-and-touch.md) | Judging a script before running it: its requirements, the programs it starts, the files it writes, its network use and its tests. |

## When agents load this subskill

Open when a script can do a chore on a Rust project: check rounds, exact edits, looking into a dependency, testing a test, or clearing old build output.

## The work behind the scripts

The scripts take pass or fail from cargo's exit codes and JSON messages, and the test totals from the summary line of each test program. Their tests run cargo on small crates and cover the traps the scripts are for: a failure hidden by a pipe, a filter that matches no test, a crashed or hanging test program, Windows line endings, an old build and a run that is cut off. The cleanup script is tested on build folders in Cargo's old and new layout, with files that must stay, builds and programs that run meanwhile, and keys pressed in a real terminal.

## Contributing

Pull requests need an approved issue first, as [CONTRIBUTING](../../.github/CONTRIBUTING.md) explains.

## Sources and license

Skill reference documentation is interpreted content for use in open source projects. Check against [official documentation sources](https://doc.rust-lang.org/1.100.1/cargo/) when dealing with defects or issues that may come up from interpreting this skill's references.

Licensed under **Apache-2.0**; see [LICENSE](../../LICENSE). Part of the [Agent Kaizen](https://github.com/LevyBytes/agent-kaizen) skill library.
