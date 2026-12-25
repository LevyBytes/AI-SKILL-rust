# `clippy::explicit_into_iter_loop` (pedantic)

Group: `clippy::pedantic`. Default level: allow. Added in: pre 1.29.0.

Message: for-looping over `_.into_iter()` when `_` would do

## What it does

Checks for loops on `y.into_iter()` where `y` will do, and
suggests the latter.

## Why is this bad?

Readability.

## Example

```rust,no_run
# let y = vec![1];
// with `y` a `Vec` or slice:
for x in y.into_iter() {
    // ..
}
```

can be rewritten to

```rust,no_run
# let y = vec![1];
for x in y {
    // ..
}
```

Source: [`loops/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/loops/mod.rs#L147).
