# `clippy::manual_swap` (complexity)

Group: `clippy::complexity`. Default level: warn. Added in: pre 1.29.0.

Message: manual swap of two variables

## What it does

Checks for manual swapping.

Note that the lint will not be emitted in const blocks, as the suggestion would not be applicable.

## Why is this bad?

The `std::mem::swap` function exposes the intent better
without deinitializing or copying either variable.

## Example

```rust,no_run
let mut a = 42;
let mut b = 1337;

let t = b;
b = a;
a = t;
```

Use std::mem::swap():

```rust,no_run
let mut a = 1;
let mut b = 2;
std::mem::swap(&mut a, &mut b);
```

Source: [`swap.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/swap.rs#L47).
