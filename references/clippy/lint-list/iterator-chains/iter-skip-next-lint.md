# `clippy::iter_skip_next` (style)

Group: `clippy::style`. Default level: warn. Added in: pre 1.29.0.

Message: using `.skip(x).next()` on an iterator

## What it does

Checks for usage of `.skip(x).next()` on iterators.

## Why is this bad?

`.nth(x)` is cleaner

## Example

```rust,no_run
let some_vec = vec![0, 1, 2, 3];
let bad_vec = some_vec.iter().skip(3).next();
let bad_slice = &some_vec[..].iter().skip(3).next();
```

The correct use would be:

```rust,no_run
let some_vec = vec![0, 1, 2, 3];
let bad_vec = some_vec.iter().nth(3);
let bad_slice = &some_vec[..].iter().nth(3);
```

Source: [`methods/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/methods/mod.rs#L1588).
