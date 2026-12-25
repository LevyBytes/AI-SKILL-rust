# `clippy::iterator_step_by_zero` (correctness)

Group: `clippy::correctness`. Default level: deny. Added in: pre 1.29.0.

Message: using `Iterator::step_by(0)`, which will panic at runtime

## What it does

Checks for calling `.step_by(0)` on iterators which panics.

## Why is this bad?

This very much looks like an oversight. Use `panic!()` instead if you
actually intend to panic.

## Example

```rust,should_panic
for x in (0..100).step_by(0) {
    //..
}
```

Source: [`methods/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/methods/mod.rs#L1659).
