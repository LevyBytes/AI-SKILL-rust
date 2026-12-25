# `clippy::implicit_clone` (pedantic)

Group: `clippy::pedantic`. Default level: allow. Added in: 1.52.0.

Message: implicitly cloning a value by invoking a function on its dereferenced type

## What it does

Checks for the usage of `_.to_owned()`, `vec.to_vec()`, or similar when calling `_.clone()` would be clearer.

## Why is this bad?

These methods do the same thing as `_.clone()` but may be confusing as
to why we are calling `to_vec` on something that is already a `Vec` or calling `to_owned` on something that is already owned.

## Example

```rust,no_run
let a = vec![1, 2, 3];
let b = a.to_vec();
let c = a.to_owned();
```

Use instead:

```rust,no_run
let a = vec![1, 2, 3];
let b = a.clone();
let c = a.clone();
```

Source: [`methods/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/methods/mod.rs#L1059).
