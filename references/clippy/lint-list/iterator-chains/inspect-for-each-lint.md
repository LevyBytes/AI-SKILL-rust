# `clippy::inspect_for_each` (complexity)

Group: `clippy::complexity`. Default level: warn. Added in: 1.51.0.

Message: using `.inspect().for_each()`, which can be replaced with `.for_each()`

## What it does

Checks for usage of `inspect().for_each()`.

## Why is this bad?

It is the same as performing the computation
inside `inspect` at the beginning of the closure in `for_each`.

## Example

```rust,no_run
[1,2,3,4,5].iter()
.inspect(|&x| println!("inspect the number: {}", x))
.for_each(|&x| {
    assert!(x >= 0);
});
```

Can be written as

```rust,no_run
[1,2,3,4,5].iter()
.for_each(|&x| {
    println!("inspect the number: {}", x);
    assert!(x >= 0);
});
```

Source: [`methods/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/methods/mod.rs#L1109).
