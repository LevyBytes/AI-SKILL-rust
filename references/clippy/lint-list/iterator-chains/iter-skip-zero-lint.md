# `clippy::iter_skip_zero` (correctness)

Group: `clippy::correctness`. Default level: deny. Added in: 1.73.0.

Message: disallows `.skip(0)`

## What it does

Checks for usage of `.skip(0)` on iterators.

## Why is this bad?

This was likely intended to be `.skip(1)` to skip the first element, as `.skip(0)` does
nothing. If not, the call should be removed.

## Example

```rust,no_run
let v = vec![1, 2, 3];
let x = v.iter().skip(0).collect::<Vec<_>>();
let y = v.iter().collect::<Vec<_>>();
assert_eq!(x, y);
```

Source: [`methods/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/methods/mod.rs#L1613).
