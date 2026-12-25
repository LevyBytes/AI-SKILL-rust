# `clippy::filter_map_identity` (complexity)

Group: `clippy::complexity`. Default level: warn. Added in: 1.52.0.

Message: call to `filter_map` where `flatten` is sufficient

## What it does

Checks for usage of `filter_map(|x| x)`.

## Why is this bad?

Readability, this can be written more concisely by using `flatten`.

## Example

```rust,no_run
# let iter = vec![Some(1)].into_iter();
iter.filter_map(|x| x);
```

Use instead:

```rust,no_run
# let iter = vec![Some(1)].into_iter();
iter.flatten();
```

Source: [`methods/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/methods/mod.rs#L807).
