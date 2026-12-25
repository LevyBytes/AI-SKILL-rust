# `clippy::wildcard_dependencies` (cargo)

Group: `clippy::cargo`. Default level: allow. Added in: 1.32.0.

Message: wildcard dependencies being used

## What it does

Checks for wildcard dependencies in the `Cargo.toml`.

## Why is this bad?

[As the edition guide says](https://rust-lang-nursery.github.io/edition-guide/rust-2018/cargo-and-crates-io/crates-io-disallows-wildcard-dependencies.html),
it is highly unlikely that you work with any possible version of your dependency,
and wildcard dependencies would cause unnecessary breakage in the ecosystem.

## Example

```toml
[dependencies]
regex = "*"
```

Use instead:

```toml
[dependencies]
# allow patch updates, but not minor or major version changes
some_crate_1 = "~1.2.3"

# pin the version to a specific version
some_crate_2 = "=1.2.3"
```

Source: [`cargo/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/cargo/mod.rs#L184).
