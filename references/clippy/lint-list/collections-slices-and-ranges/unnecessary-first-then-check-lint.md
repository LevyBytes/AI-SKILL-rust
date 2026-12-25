# `clippy::unnecessary_first_then_check` (complexity)

Group: `clippy::complexity`. Default level: warn. Added in: 1.83.0.

Message: calling `.first().is_some()` or `.first().is_none()` instead of `.is_empty()`

## What it does

Checks the usage of `.first().is_some()` or `.first().is_none()` to check if a slice is
empty.

## Why is this bad?

Using `.is_empty()` is shorter and better communicates the intention.

## Example

```rust,no_run
let v = vec![1, 2, 3];
if v.first().is_none() {
    // The vector is empty...
}
```

Use instead:

```rust,no_run
let v = vec![1, 2, 3];
if v.is_empty() {
    // The vector is empty...
}
```

Source: [`methods/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/methods/mod.rs#L4323).
