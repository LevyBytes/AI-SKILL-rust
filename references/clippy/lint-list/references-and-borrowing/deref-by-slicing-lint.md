# `clippy::deref_by_slicing` (restriction)

Group: `clippy::restriction`. Default level: allow. Added in: 1.61.0.

Message: slicing instead of dereferencing

## What it does

Checks for slicing expressions which are equivalent to dereferencing the
value.

## Why restrict this?

Some people may prefer to dereference rather than slice.

## Example

```rust,no_run
let vec = vec![1, 2, 3];
let slice = &vec[..];
```

Use instead:

```rust,no_run
let vec = vec![1, 2, 3];
let slice = &*vec;
```

Source: [`redundant_slicing.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/redundant_slicing.rs#L14).
