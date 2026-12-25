# `clippy::iter_overeager_cloned` (perf)

Group: `clippy::perf`. Default level: warn. Added in: 1.60.0.

Message: using `cloned()` early with `Iterator::iter()` can lead to some performance inefficiencies

## What it does

Checks for usage of `_.cloned().<func>()` where call to `.cloned()` can be postponed.

## Why is this bad?

It's often inefficient to clone all elements of an iterator, when eventually, only some
of them will be consumed.

## Known Problems

This `lint` removes the side of effect of cloning items in the iterator.
A code that relies on that side-effect could fail.

## Examples

```rust,no_run
# let vec = vec!["string".to_string()];
vec.iter().cloned().take(10);
vec.iter().cloned().last();
```

Use instead:

```rust,no_run
# let vec = vec!["string".to_string()];
vec.iter().take(10).cloned();
vec.iter().last().cloned();
```

Source: [`methods/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/methods/mod.rs#L1557).
