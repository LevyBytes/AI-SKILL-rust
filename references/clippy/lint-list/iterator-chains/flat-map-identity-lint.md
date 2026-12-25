# `clippy::flat_map_identity` (complexity)

Group: `clippy::complexity`. Default level: warn. Added in: 1.39.0.

Message: call to `flat_map` where `flatten` is sufficient

## What it does

Checks for usage of `flat_map(|x| x)`.

## Why is this bad?

Readability, this can be written more concisely by using `flatten`.

## Example

```rust,no_run
# let iter = vec![vec![0]].into_iter();
iter.flat_map(|x| x);
```

Can be written as

```rust,no_run
# let iter = vec![vec![0]].into_iter();
iter.flatten();
```

Source: [`methods/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/methods/mod.rs#L878).
