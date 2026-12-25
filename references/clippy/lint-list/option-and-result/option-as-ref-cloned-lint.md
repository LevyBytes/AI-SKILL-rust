# `clippy::option_as_ref_cloned` (pedantic)

Group: `clippy::pedantic`. Default level: allow. Added in: 1.77.0.

Message: cloning an `Option` via `as_ref().cloned()`

## What it does

Checks for usage of `.as_ref().cloned()` and `.as_mut().cloned()` on `Option`s

## Why is this bad?

This can be written more concisely by cloning the `Option` directly.

## Example

```rust,no_run
fn foo(bar: &Option<Vec<u8>>) -> Option<Vec<u8>> {
    bar.as_ref().cloned()
}
```

Use instead:

```rust,no_run
fn foo(bar: &Option<Vec<u8>>) -> Option<Vec<u8>> {
    bar.clone()
}
```

Source: [`methods/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/methods/mod.rs#L2885).
