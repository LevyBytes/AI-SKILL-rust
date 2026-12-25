# `clippy::redundant_slicing` (complexity)

Group: `clippy::complexity`. Default level: warn. Added in: 1.51.0.

Message: redundant slicing of the whole range of a type

## What it does

Checks for redundant slicing expressions which use the full range, and
do not change the type.

## Why is this bad?

It unnecessarily adds complexity to the expression.

## Known problems

If the type being sliced has an implementation of `Index<RangeFull>`
that actually changes anything then it can't be removed. However, this would be surprising
to people reading the code and should have a note with it.

## Example

```rust,ignore
fn get_slice(x: &[u32]) -> &[u32] {
    &x[..]
}
```

Use instead:

```rust,ignore
fn get_slice(x: &[u32]) -> &[u32] {
    x
}
```

Source: [`redundant_slicing.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/redundant_slicing.rs#L38).
