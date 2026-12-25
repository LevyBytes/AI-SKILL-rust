# Unstable Cargo reports: build analysis, `-Z section-timings`, `cargo package --message-format` and `rustc-unicode`

## Build analysis

* Original Issue: [rust-lang/rust-project-goals#332](https://github.com/rust-lang/rust-project-goals/pull/332)
* Tracking Issue: [#15844](https://github.com/rust-lang/cargo/issues/15844)

The `-Zbuild-analysis` feature records and persists detailed build metrics on disk,
with new commands to query past builds.

When enabled,
Cargo writes build logs in JSONL format to the `$CARGO_HOME/log/` directory
Each cargo invocation produces a log file named with a unique session ID.
These logs contain timing information, rebuild reasons, and other build metadata
that can be analyzed with the `cargo report` subcommands.

To enable build analysis, add the following [Cargo configuration](../../configuration/config-files-and-precedence.md):

```toml
# Example config.toml file.

[unstable]
build-analysis = true

# Enable the build metric collection
[build.analysis]
enabled = true
```

Setting it on a stable toolchain only emits an unknown config warning,
so it's safe to keep enabled in your Cargo configuration.

### `cargo report` commands

The following commands are available under `-Zbuild-analysis`:

- `cargo report sessions` --- Lists previous build sessions.
  Use this to find session IDs for other report commands.
- `cargo report timings` --- Generates an HTML timing report from a previous session,
  similar to `cargo build --timings` but without rebuilding.
- `cargo report rebuilds` --- Reports why crates were rebuilt,
  helping diagnose unexpected recompilations.

## section-timings

* Original Pull Request: [#15780](https://github.com/rust-lang/cargo/pull/15780)
* Tracking Issue: [#15817](https://github.com/rust-lang/cargo/issues/15817)

This feature can be used to extend the output of `cargo build --timings`. It will tell rustc
to produce timings of individual compilation sections, which will be then displayed in the timings
HTML/JSON output.

```console
cargo +nightly -Zsection-timings build --timings
```

## Package message format

* Original Issue: [#11666](https://github.com/rust-lang/cargo/issues/11666)
* Tracking Issue: [#15353](https://github.com/rust-lang/cargo/issues/15353)

The `--message-format` flag in `cargo package` controls the output message format.
Currently, it only works with the `--list` flag and affects the file listing format,
Requires `-Zunstable-options`.
See [`cargo package --message-format`](../../../cargo-commands/publishing-commands/cargo-package/cargo-package-list-and-verify-options.md)
for more information.

## `rustc-unicode`

* Tracking Issue: [rust#148607](https://github.com/rust-lang/rust/issues/148607)

Enable `rustc`'s unicode error format in Cargo's error messages

Source: [`unstable`](https://doc.rust-lang.org/1.100.1/cargo/reference/unstable.html#build-analysis).
