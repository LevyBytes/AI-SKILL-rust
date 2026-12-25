# Stabilized configuration options: `--config`, `include`, `[env]`, `[patch]` and `build.warnings`

## configurable-env

The `configurable-env` feature to specify environment variables in Cargo
configuration has been stabilized in the 1.56 release. See the [config
documentation](../../configuration/compiler-settings/env-table.md) for more information about configuring
environment variables.

## patch-in-config

The `-Z patch-in-config` flag, and the corresponding support for
`[patch]` section in Cargo configuration files has been stabilized in
the 1.56 release. See the [patch field](../../configuration/paths-and-patch.md#patch) for more
information.

## config-cli

The `--config` CLI option has been stabilized in the 1.63 release. See
the [config documentation](../../configuration/command-line-overrides.md) for more
information.

## config-include

Support for including extra configuration files via the `include` config key
has been stabilized in 1.93.0.
See the [`include` config documentation](../../configuration/include-extra-files.md#include) for more.

## warnings

The `build.warnings` config field has been stabilized in Rust 1.97.

Source: [`unstable`](https://doc.rust-lang.org/1.100.1/cargo/reference/unstable.html#configurable-env).
