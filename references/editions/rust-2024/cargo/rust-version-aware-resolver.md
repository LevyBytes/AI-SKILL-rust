# Cargo: Rust-version aware resolver, `resolver = "3"`

## Summary

- `edition = "2024"` implies `resolver = "3"` in `Cargo.toml` which enables a Rust-version aware dependency resolver.

## Details

Since Rust 1.84.0, Cargo has opt-in support for compatibility with
[`package.rust-version`](../../../cargo/cargo-reference/the-manifest-format/rust-version/field-and-its-uses.md) to be considered when selecting dependency versions
by setting [`resolver.incompatible-rust-versions = "fallback"`](../../../cargo/cargo-reference/configuration/resolver.md#resolverincompatible-rust-versions) in `.cargo/config.toml`.

Starting in Rust 2024, this will be the default.
That is, writing `edition = "2024"` in `Cargo.toml` will imply `resolver = "3"`
which will imply [`resolver.incompatible-rust-versions = "fallback"`](../../../cargo/cargo-reference/configuration/resolver.md#resolverincompatible-rust-versions).

The resolver is a global setting for a [workspace](../../../cargo/cargo-reference/workspaces/root-package-and-virtual-manifest.md), and the setting is ignored in dependencies.
The setting is only honored for the top-level package of the workspace.
If you are using a [virtual workspace](../../../cargo/cargo-reference/workspaces/root-package-and-virtual-manifest.md#virtual-workspace), you will still need to explicitly set the [`resolver` field](../../../cargo/cargo-reference/specifying-dependencies/dependency-resolution/resolver-versions.md)
in the `[workspace]` definition if you want to opt in to the new resolver.

For more details on how Rust-version aware dependency resolution works, see [the Cargo book](../../../cargo/cargo-reference/specifying-dependencies/dependency-resolution/rust-version.md).

## Migration

There are no automated migration tools for updating for the new resolver.

We recommend projects
[verify against the latest dependencies in CI](../../../cargo/cargo-guide/continuous-integration/verifying-latest-dependencies.md)
to catch bugs in dependencies as soon as possible.

Source: [`cargo-resolver`](https://doc.rust-lang.org/1.100.1/edition-guide/rust-2024/cargo-resolver.html).
