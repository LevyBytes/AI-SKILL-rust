# `clippy::zst_offset` (correctness)

Group: `clippy::correctness`. Default level: deny. Added in: 1.41.0.

Message: Check for offset calculations on raw pointers to zero-sized types

## What it does

Checks for `offset(_)`, `wrapping_`{`add`, `sub`}, etc. on raw pointers to
zero-sized types

## Why is this bad?

This is a no-op, and likely unintended

## Example

```rust,no_run
unsafe { (&() as *const ()).offset(1) };
```

Source: [`methods/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/methods/mod.rs#L4985).
