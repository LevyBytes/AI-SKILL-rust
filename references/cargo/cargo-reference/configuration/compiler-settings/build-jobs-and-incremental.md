# `[build]` table: `build.jobs`, `build.incremental` and the unused `build.pipelining`

## `[build]`

The `[build]` table controls build-time operations and compiler settings.

## `build.jobs`

* Type: integer or string
* Default: number of logical CPUs
* Environment: `CARGO_BUILD_JOBS`

Sets the maximum number of compiler processes to run in parallel. If negative,
it sets the maximum number of compiler processes to the number of logical CPUs
plus provided value. Should not be 0. If a string `default` is provided, it sets
the value back to defaults.

Can be overridden with the `--jobs` CLI option.

## `build.incremental`

* Type: bool
* Default: from profile
* Environment: `CARGO_BUILD_INCREMENTAL` or `CARGO_INCREMENTAL`

Whether or not to perform [incremental compilation](../../profiles/incremental.md).

In environments with `CI` set, the default if not set is `CARGO_BUILD_INCREMENTAL=false`.
Otherwise, the default is to use the value from the [profile](../../profiles/incremental.md).

The `CARGO_INCREMENTAL` environment variable can be set to `1` to force enable
incremental compilation for all profiles, or `0` to disable it. This env var
overrides the config setting.

## `build.pipelining`

This option is deprecated and unused. Cargo always has pipelining enabled.

Source: [`config`](https://doc.rust-lang.org/1.100.1/cargo/reference/config.html#build).
