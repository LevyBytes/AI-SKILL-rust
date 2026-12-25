# `clippy::suspicious_map` (suspicious)

Group: `clippy::suspicious`. Default level: warn. Added in: 1.39.0.

Message: suspicious usage of map

## What it does

Checks for calls to `map` followed by a `count`.

## Why is this bad?

It looks suspicious. Maybe `map` was confused with `filter`.
If the `map` call is intentional, this should be rewritten
using `inspect`. Or, if you intend to drive the iterator to
completion, you can just use `for_each` instead.

## Example

```rust,no_run
let _ = (0..3).map(|x| x + 2).count();
```

Source: [`methods/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/methods/mod.rs#L3890).
