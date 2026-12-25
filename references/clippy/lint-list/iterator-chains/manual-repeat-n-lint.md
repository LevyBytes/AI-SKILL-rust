# `clippy::manual_repeat_n` (style)

Group: `clippy::style`. Default level: warn. Added in: 1.86.0.

Message: detect `repeat().take()` that can be replaced with `repeat_n()`

## What it does

Checks for `repeat().take()` that can be replaced with `repeat_n()`.

## Why is this bad?

Using `repeat_n()` is more concise and clearer. Also, `repeat_n()` is sometimes faster than `repeat().take()` when the type of the element is non-trivial to clone because the original value can be reused for the last `.next()` call rather than always cloning.

## Example

```rust,no_run
let _ = std::iter::repeat(10).take(3);
```

Use instead:

```rust,no_run
let _ = std::iter::repeat_n(10, 3);
```

## Configuration

- [`msrv`](../../configuration/lint-configuration/msrv.md) (default: `current version`)

Source: [`methods/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/methods/mod.rs#L2046).
