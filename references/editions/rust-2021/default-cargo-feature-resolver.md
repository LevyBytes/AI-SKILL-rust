# Default Cargo feature resolver: `resolver = "2"`

## Summary

- `edition = "2021"` implies `resolver = "2"` in `Cargo.toml`.

## Details

Since Rust 1.51.0, Cargo has opt-in support for a [new feature resolver](../../cargo/cargo-reference/specifying-dependencies/dependency-resolution/features.md#feature-resolver-version-2)
which can be activated with `resolver = "2"` in `Cargo.toml`.

Starting in Rust 2021, this will be the default.
That is, writing `edition = "2021"` in `Cargo.toml` will imply `resolver = "2"`.

The resolver is a global setting for a [workspace](../../cargo/cargo-reference/workspaces/root-package-and-virtual-manifest.md), and the setting is ignored in dependencies.
The setting is only honored for the top-level package of the workspace.
If you are using a [virtual workspace](../../cargo/cargo-reference/workspaces/root-package-and-virtual-manifest.md#virtual-workspace), you will still need to explicitly set the [`resolver` field](../../cargo/cargo-reference/specifying-dependencies/dependency-resolution/resolver-versions.md)
in the `[workspace]` definition if you want to opt-in to the new resolver.

The new feature resolver no longer merges all requested features for
crates that are depended on in multiple ways.
See [the announcement of Rust 1.51](https://blog.rust-lang.org/2021/03/25/Rust-1.51.0.html#cargos-new-feature-resolver) for details.

## Migration

There are no automated migration tools for updating for the new resolver.
For most projects, there are usually few or no changes as a result of updating.

When updating with `cargo fix --edition`, Cargo will display a report if the new resolver will build dependencies with different features.
It may look something like this:

> note: Switching to Edition 2021 will enable the use of the version 2 feature resolver in Cargo.
> This may cause some dependencies to be built with fewer features enabled than previously.
> More information about the resolver changes may be found at [https://doc.rust-lang.org/nightly/edition-guide/rust-2021/default-cargo-resolver.html](default-cargo-feature-resolver.md) 
> When building the following dependencies, the given features will no longer be used:
>
> ```text
>   bstr v0.2.16: default, lazy_static, regex-automata, unicode
>   libz-sys v1.1.3 (as host dependency): libc
> ```

This lets you know that certain dependencies will no longer be built with the given features.

Source: [`default-cargo-resolver`](https://doc.rust-lang.org/1.100.1/edition-guide/rust-2021/default-cargo-resolver.html).
