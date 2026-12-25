# `clippy::unnecessary_fold` (style)

Group: `clippy::style`. Default level: warn. Added in: pre 1.29.0.

Message: using `fold` when a more succinct alternative exists

## What it does

Checks for usage of `fold` when a more succinct alternative exists.
Specifically, this checks for `fold`s which could be replaced by `any`, `all`,
`sum` or `product`, and for folds over an `Option`'s iterator which could be
replaced by `map_or`.

## Why is this bad?

Readability.

## Example

```rust,no_run
(0..3).fold(false, |acc, x| acc || x > 2);
# let opt = Some(1);
opt.iter().fold(0, |acc, x| acc | x);
```

Use instead:

```rust,no_run
(0..3).any(|x| x > 2);
# let opt = Some(1);
opt.as_ref().map_or(0, |x| 0 | x);
```

Source: [`methods/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/methods/mod.rs#L4351).
