# `clippy::clear_with_drain` (nursery)

Group: `clippy::nursery`. Default level: allow. Added in: 1.70.0.

Message: calling `drain` in order to `clear` a container

## What it does

Checks for usage of `.drain(..)` for the sole purpose of clearing a container.

## Why is this bad?

This creates an unnecessary iterator that is dropped immediately.

Calling `.clear()` also makes the intent clearer.

## Example

```rust,no_run
let mut v = vec![1, 2, 3];
v.drain(..);
```

Use instead:

```rust,no_run
let mut v = vec![1, 2, 3];
v.clear();
```

Source: [`methods/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/methods/mod.rs#L397).
