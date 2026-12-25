# `profile.<name>.*` keys with their types and environment variables

## `profile.<name>.codegen-units`

* Type: integer
* Default: See profile docs.
* Environment: `CARGO_PROFILE_<name>_CODEGEN_UNITS`

See [codegen-units](../../profiles/opt-level-lto-and-codegen-units.md#codegen-units).

## `profile.<name>.debug`

* Type: integer or boolean
* Default: See profile docs.
* Environment: `CARGO_PROFILE_<name>_DEBUG`

See [debug](../../profiles/debug-split-debuginfo-and-strip.md#debug).

## `profile.<name>.split-debuginfo`

* Type: string
* Default: See profile docs.
* Environment: `CARGO_PROFILE_<name>_SPLIT_DEBUGINFO`

See [split-debuginfo](../../profiles/debug-split-debuginfo-and-strip.md#split-debuginfo).

## `profile.<name>.debug-assertions`

* Type: boolean
* Default: See profile docs.
* Environment: `CARGO_PROFILE_<name>_DEBUG_ASSERTIONS`

See [debug-assertions](../../profiles/debug-assertions-and-overflow-checks.md#debug-assertions).

## `profile.<name>.incremental`

* Type: boolean
* Default: See profile docs.
* Environment: `CARGO_PROFILE_<name>_INCREMENTAL`

See [incremental](../../profiles/incremental.md).

## `profile.<name>.lto`

* Type: string or boolean
* Default: See profile docs.
* Environment: `CARGO_PROFILE_<name>_LTO`

See [lto](../../profiles/opt-level-lto-and-codegen-units.md#lto).

## `profile.<name>.overflow-checks`

* Type: boolean
* Default: See profile docs.
* Environment: `CARGO_PROFILE_<name>_OVERFLOW_CHECKS`

See [overflow-checks](../../profiles/debug-assertions-and-overflow-checks.md#overflow-checks).

## `profile.<name>.opt-level`

* Type: integer or string
* Default: See profile docs.
* Environment: `CARGO_PROFILE_<name>_OPT_LEVEL`

See [opt-level](../../profiles/opt-level-lto-and-codegen-units.md#opt-level).

## `profile.<name>.panic`

* Type: string
* Default: See profile docs.
* Environment: `CARGO_PROFILE_<name>_PANIC`

See [panic](../../profiles/panic.md).

## `profile.<name>.rpath`

* Type: boolean
* Default: See profile docs.
* Environment: `CARGO_PROFILE_<name>_RPATH`

See [rpath](../../profiles/rpath.md).

## `profile.<name>.strip`

* Type: string or boolean
* Default: See profile docs.
* Environment: `CARGO_PROFILE_<name>_STRIP`

See [strip](../../profiles/debug-split-debuginfo-and-strip.md#strip).

Source: [`config`](https://doc.rust-lang.org/1.100.1/cargo/reference/config.html#profilenamecodegen-units).
