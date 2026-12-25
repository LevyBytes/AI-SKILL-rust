# Cargo options for a build: `--jobs`, `--timings` and `--target-dir`

**`-j` *N***, **`--jobs` *N***

Commands with this option: `build`, `check`, `doc`, `fix`, `run`, `rustc`, `rustdoc`, `test`, `install`, `package`, `publish`.

Number of parallel jobs to run. May also be specified with the
`build.jobs` [config value](../../cargo-reference/configuration/config-files-and-precedence.md). Defaults to
the number of logical CPUs. If negative, it sets the maximum number of
parallel jobs to the number of logical CPUs plus provided value. If
a string `default` is provided, it sets the value back to defaults.
Should not be 0.

**`--timings`**

Commands with this option: `bench`, `build`, `check`, `doc`, `fix`, `run`, `rustc`, `rustdoc`, `test`, `install`.

Output information how long each compilation takes, and track concurrency
information over time.

A file `cargo-timing.html` will be written to the `target/cargo-timings`
directory at the end of the build. An additional report with a timestamp
in its filename is also written if you want to look at a previous run.
These reports are suitable for human consumption only, and do not provide
machine-readable timing data.

**`--target-dir` *directory***

Commands with this option: `bench`, `build`, `check`, `clean`, `doc`, `fix`, `run`, `rustc`, `rustdoc`, `test`, `package`, `publish`.

Directory for all generated artifacts and intermediate files. May also be
specified with the `CARGO_TARGET_DIR` environment variable, or the
`build.target-dir` [config value](../../cargo-reference/configuration/config-files-and-precedence.md).
Defaults to `target` in the root of the workspace.

Source: [`cargo-build`](https://doc.rust-lang.org/1.100.1/cargo/commands/cargo-build.html#compilation-options).
