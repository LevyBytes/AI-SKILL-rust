# `[profile]` table in configuration, with `build-override` and `package` sub-tables

The `[profile]` table can be used to globally change profile settings, and
override settings specified in `Cargo.toml`. It has the same syntax and
options as profiles specified in `Cargo.toml`. See the [Profiles chapter](../../profiles/defining-and-changing-profiles.md) for
details about the options.

## `[profile.<name>.build-override]`

* Environment: `CARGO_PROFILE_<name>_BUILD_OVERRIDE_<key>`

The build-override table overrides settings for build scripts, proc macros,
and their dependencies. It has the same keys as a normal profile. See the
[overrides section](../../profiles/overrides.md) for more details.

## `[profile.<name>.package.<name>]`

* Environment: not supported

The package table overrides settings for specific packages. It has the same
keys as a normal profile, minus the `panic`, `lto`, and `rpath` settings. See
the [overrides section](../../profiles/overrides.md) for more details.

Source: [`config`](https://doc.rust-lang.org/1.100.1/cargo/reference/config.html#profile).
