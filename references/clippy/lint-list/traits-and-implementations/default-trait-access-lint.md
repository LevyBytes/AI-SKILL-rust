# `clippy::default_trait_access` (pedantic)

Group: `clippy::pedantic`. Default level: allow. Added in: pre 1.29.0.

Message: checks for literal calls to `Default::default()`

## What it does

Checks for literal calls to `Default::default()`.

## Why is this bad?

It's easier for the reader if the name of the type is used, rather than the
generic `Default`.

## Example

```rust,no_run
let s: String = Default::default();
```

Use instead:

```rust,no_run
let s = String::default();
```

Source: [`default.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/default.rs#L14).
