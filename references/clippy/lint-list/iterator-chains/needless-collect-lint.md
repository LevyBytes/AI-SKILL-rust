# `clippy::needless_collect` (nursery)

Group: `clippy::nursery`. Default level: allow. Added in: 1.30.0.

Message: collecting an iterator when collect is not needed

## What it does

Checks for functions collecting an iterator when collect
is not needed.

## Why is this bad?

`collect` causes the allocation of a new data structure,
when this allocation may not be needed.

## Example

```rust,no_run
# let iterator = vec![1].into_iter();
let len = iterator.collect::<Vec<_>>().len();
```

Use instead:

```rust,no_run
# let iterator = vec![1].into_iter();
let len = iterator.count();
```

Source: [`methods/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/methods/mod.rs#L2630).
