# `clippy::deprecated_clippy_cfg_attr` (suspicious)

Group: `clippy::suspicious`. Default level: warn. Added in: 1.78.0.

Message: usage of `cfg(feature = "cargo-clippy")` instead of `cfg(clippy)`

## What it does

Checks for `#[cfg_attr(feature = "cargo-clippy", ...)]` and for
`#[cfg(feature = "cargo-clippy")]` and suggests to replace it with
`#[cfg_attr(clippy, ...)]` or `#[cfg(clippy)]`.

## Why is this bad?

This feature has been deprecated for years and shouldn't be used anymore.

## Example

```rust,no_run
#[cfg(feature = "cargo-clippy")]
struct Bar;
```

Use instead:

```rust,no_run
#[cfg(clippy)]
struct Bar;
```

Source: [`attrs/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/attrs/mod.rs#L138).
