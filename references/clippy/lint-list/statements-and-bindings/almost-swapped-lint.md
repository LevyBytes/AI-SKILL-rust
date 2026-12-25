# `clippy::almost_swapped` (correctness)

Group: `clippy::correctness`. Default level: deny. Added in: pre 1.29.0.

Message: `foo = bar; bar = foo` sequence

## What it does

Checks for `foo = bar; bar = foo` sequences.

## Why is this bad?

This looks like a failed attempt to swap.

## Example

```rust,no_run
# let mut a = 1;
# let mut b = 2;
a = b;
b = a;
```

If swapping is intended, use `swap()` instead:

```rust,no_run
# let mut a = 1;
# let mut b = 2;
std::mem::swap(&mut a, &mut b);
```

Source: [`swap.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/swap.rs#L21).
