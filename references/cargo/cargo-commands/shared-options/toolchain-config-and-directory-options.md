# Cargo common options: `+toolchain`, `--config`, `-C`, `--help` and `-Z`

Every command of the Cargo manual takes these options.

**`+`*toolchain***

If Cargo has been installed with rustup, and the first argument to `cargo`
begins with `+`, it will be interpreted as a rustup toolchain name (such
as `+stable` or `+nightly`).
See the [rustup documentation](https://rust-lang.github.io/rustup/overrides.html)
for more information about how toolchain overrides work.

**`--config` *KEY=VALUE* or *PATH***

Overrides a Cargo configuration value. The argument should be in TOML syntax of `KEY=VALUE`,
or provided as a path to an extra configuration file. This flag may be specified multiple times.
See the [command-line overrides section](../../cargo-reference/configuration/command-line-overrides.md) for more information.

**`-C` *PATH***

Changes the current working directory before executing any specified operations. This affects
things like where cargo looks by default for the project manifest (`Cargo.toml`), as well as
the directories searched for discovering `.cargo/config.toml`, for example. This option must
appear before the command name, for example `cargo -C path/to/my-project build`.

This option is only available on the [nightly
channel](../../../book/appendix/stability-without-stagnation.md) and
requires the `-Z unstable-options` flag to enable (see
[#10098](https://github.com/rust-lang/cargo/issues/10098)).

**`-h`**, **`--help`**

Prints help information.

**`-Z` *flag***

Unstable (nightly-only) flags to Cargo. Run `cargo -Z help` for details.

Source: [`cargo-build`](https://doc.rust-lang.org/1.100.1/cargo/commands/cargo-build.html#common-options).
