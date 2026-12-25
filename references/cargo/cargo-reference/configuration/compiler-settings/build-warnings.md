# `build.warnings`: allow or deny lint warnings in local packages

* Type: string
* Default: `"warn"`
* Environment: `CARGO_BUILD_WARNINGS`

Adjust the effective level of lint warnings for local packages.
Allowed levels are:

* `"warn"`: continue to emit the lints as warnings (default).
* `"allow"`: hide the lints.
* `"deny"`: emit an error for a crate that has lint warnings.
  Use `--keep-going` to see the lint warnings for all dependent crates.

Only warnings that are lints (i.e. level is adjustable) are affected,
e.g. leaving as-is non-lint warnings or warnings from dependencies visible through `--verbose --verbose`.

> **MSRV:** Respected as of 1.97.

Source: [`config`](https://doc.rust-lang.org/1.100.1/cargo/reference/config.html#buildwarnings).
