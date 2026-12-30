# Project scripts

[Area overview](README.md).

- Open when checking a project's format, lints, build, tests or documentation, on Windows, Linux or in WSL, or when finding a test that fails now and then. [Check rounds with `rust_check.py`](check-rounds.md).
- Open when one change touches several places or files and each old text is known exactly. [Exact edits in several files with `apply_edits.py`](exact-text-edits.md).
- Open when the answer is in a dependency's code: a signature, an edge case or a feature, in the version the project uses. [A dependency's source with `crate_source.py`](dependency-source.md).
- Open when a fix has a test and it is not shown yet that the test fails without the fix. [Show that a test guards a fix with `revert_check.py`](test-that-guards-a-fix.md).
- Open when Rust build folders fill the disk, or when old `target` folders should be found, measured and cleared: debug, release, any profile, documentation or only the incremental caches. [Find old build output with `clean_builds.py`](old-build-output.md).
- Open when deleting the build output that was listed: what the screen shows, stopping and going on, messages, exit status, or how it differs from `cargo clean`. [Delete build output with `clean_builds.py delete` and stop it with any key](build-output-deletion.md).
- Open when checking what makes a folder a build folder, what each part of it is and costs to build again, or why a file stayed. [What `clean_builds.py` takes for build output, and what it leaves alone](build-output-parts.md).
- Open when a `target` folder grows too fast, or before several checkouts share one `CARGO_TARGET_DIR`. [Keep Rust build folders small](small-build-folders.md).
- Open when judging a script before running it: its requirements, the programs it starts, the files it writes, its network use and its tests. [What the project scripts need, start and write](what-the-scripts-need-and-touch.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
