# `clippy::manual_is_multiple_of` (complexity)

Group: `clippy::complexity`. Default level: warn. Added in: 1.90.0.

Message: manual implementation of `.is_multiple_of()`

## What it does

Checks for manual implementation of `.is_multiple_of()` on
unsigned integer types.

## Why is this bad?

`a.is_multiple_of(b)` is a clearer way to check for divisibility
of `a` by `b`. This expression can never panic.

## Example

```rust,no_run
# let (a, b) = (3u64, 4u64);
if a % b == 0 {
    println!("{a} is divisible by {b}");
}
```

Use instead:

```rust,no_run
# let (a, b) = (3u64, 4u64);
if a.is_multiple_of(b) {
    println!("{a} is divisible by {b}");
}
```

Source: [`operators/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/operators/mod.rs#L696).
