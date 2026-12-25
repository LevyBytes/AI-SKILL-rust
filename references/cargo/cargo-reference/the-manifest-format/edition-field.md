# The `edition` field

The `edition` key is an optional key that affects which [Rust Edition](../../../editions/about-the-edition-guide.md) your package
is compiled with. Setting the `edition` key in `[package]` will affect all
targets/crates in the package, including test suites, benchmarks, binaries,
examples, etc.

```toml
[package]
# ...
edition = '2024'
```

Most manifests have the `edition` field filled in automatically by [`cargo new`](../../cargo-commands/package-commands/cargo-new-command.md)
with the latest stable edition. By default `cargo new` creates a manifest with
the 2024 edition currently.

If the `edition` field is not present in `Cargo.toml`, then the 2015 edition is
assumed for backwards compatibility. Note that all manifests
created with [`cargo new`](../../cargo-commands/package-commands/cargo-new-command.md) will not use this historical fallback because they
will have `edition` explicitly specified to a newer value.

Source: [`manifest`](https://doc.rust-lang.org/1.100.1/cargo/reference/manifest.html#the-edition-field).
