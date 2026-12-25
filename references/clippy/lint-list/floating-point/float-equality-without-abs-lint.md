# `clippy::float_equality_without_abs` (suspicious)

Group: `clippy::suspicious`. Default level: warn. Added in: 1.48.0.

Message: float equality check without `.abs()`

## What it does

Checks for statements of the form `(a - b) < f32::EPSILON` or
`(a - b) < f64::EPSILON`. Note the missing `.abs()`.

## Why is this bad?

The code without `.abs()` is more likely to have a bug.

## Known problems

If the user can ensure that b is larger than a, the `.abs()` is
technically unnecessary. However, it will make the code more robust and doesn't have any
large performance implications. If the abs call was deliberately left out for performance
reasons, it is probably better to state this explicitly in the code, which then can be done
with an allow.

## Example

```rust,no_run
pub fn is_roughly_equal(a: f32, b: f32) -> bool {
    (a - b) < f32::EPSILON
}
```

Use instead:

```rust,no_run
pub fn is_roughly_equal(a: f32, b: f32) -> bool {
    (a - b).abs() < f32::EPSILON
}
```

Source: [`operators/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/operators/mod.rs#L487).
