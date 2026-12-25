# `clippy::min_max` (correctness)

Group: `clippy::correctness`. Default level: deny. Added in: pre 1.29.0.

Message: `min(_, max(_, _))` (or vice versa) with bounds clamping the result to a constant

## What it does

Checks for expressions where `std::cmp::min` and `max` are
used to clamp values, but switched so that the result is constant.

## Why is this bad?

This is in all probability not the intended outcome. At
the least it hurts readability of the code.

## Example

```rust,ignore
min(0, max(100, x))

// or

x.max(100).min(0)
```

It will always be equal to `0`. Probably the author meant to clamp the value
between 0 and 100, but has erroneously swapped `min` and `max`.

Source: [`minmax.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/minmax.rs#L10).
