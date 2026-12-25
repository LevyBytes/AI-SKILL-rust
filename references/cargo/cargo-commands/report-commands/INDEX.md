# Cargo report commands

- Open when giving `cargo report` and `cargo report future-incompatibilities` an option that means the same for other commands, such as `--locked`, `--offline`, `--frozen` and `--color`. [Options shared by Cargo commands](../shared-options/INDEX.md).
- Open when asking which kinds of reports Cargo can show; only `future-incompat` is supported. [`cargo report` command: synopsis, description and examples](cargo-report-description.md).
- Open when a build warns that a dependency contains code a later Rust version will reject, and the stored details are needed. [`cargo report future-incompatibilities` command: synopsis, description and examples](cargo-report-future-incompatibilities-description.md).
- Open when an older saved result or the result of one dependency should be shown, not the most recent one. [`cargo report future-incompatibilities`: choosing the report with `--id` and `--package`](cargo-report-future-incompatibilities-selection.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).

Source: [`report-commands`](https://doc.rust-lang.org/1.100.1/cargo/commands/report-commands.html).
