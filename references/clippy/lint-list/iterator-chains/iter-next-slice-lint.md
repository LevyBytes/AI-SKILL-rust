# `clippy::iter_next_slice` (style)

Group: `clippy::style`. Default level: warn. Added in: 1.46.0.

Message: using `.iter().next()` or `.iter_mut().next()` on a sliced array, which can be shortened to just `.first()` or `.first_mut()`

## What it does

Checks for usage of `iter().next()` or `iter_mut().next()` on a Slice or an Array

## Why is this bad?

These can be shortened into `.first()` or `.first_mut()`

## Example

```rust,no_run
# let a = [1, 2, 3];
# let b = vec![1, 2, 3];
# let mut c = vec![1, 2, 3];
a[2..].iter().next();
b.iter().next();
c.iter_mut().next();
```

should be written as:

```rust,no_run
# let a = [1, 2, 3];
# let b = vec![1, 2, 3];
# let mut c = vec![1, 2, 3];
a.get(2);
b.first();
c.first_mut();
```

Source: [`methods/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/methods/mod.rs#L1383).
