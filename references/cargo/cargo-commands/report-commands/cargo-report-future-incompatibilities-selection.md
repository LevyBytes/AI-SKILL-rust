# `cargo report future-incompatibilities`: choosing the report with `--id` and `--package`

## OPTIONS

**`--id` *id***

Show the report with the specified Cargo-generated id.
If not specified, shows the most recent report.

## Package Selection

By default, the package in the current working directory is selected. The `-p`
flag can be used to choose a different package in a workspace.

**`-p` *spec***, **`--package` *spec***

The package to display a report for. See [cargo-pkgid(1)](../manifest-commands/cargo-pkgid-command.md) for the SPEC
format.

Source: [`cargo-report-future-incompatibilities`](https://doc.rust-lang.org/1.100.1/cargo/commands/cargo-report-future-incompatibilities.html#options).
