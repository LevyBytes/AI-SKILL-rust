# `clippy::manual_is_infinite` (style)

Group: `clippy::style`. Default level: warn. Added in: 1.73.0.

Message: use dedicated method to check if a float is infinite

## What it does

Checks for manual `is_infinite` reimplementations
(i.e., `x == <float>::INFINITY || x == <float>::NEG_INFINITY`).

## Why is this bad?

The method `is_infinite` is shorter and more readable.

## Example

```rust,no_run
# let x = 1.0f32;
if x == f32::INFINITY || x == f32::NEG_INFINITY {}
```

Use instead:

```rust,no_run
# let x = 1.0f32;
if x.is_infinite() {}
```

Source: [`manual_float_methods.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/manual_float_methods.rs#L41).
