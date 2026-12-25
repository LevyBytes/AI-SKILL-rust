# `clippy::map_identity` (complexity)

Group: `clippy::complexity`. Default level: warn. Added in: 1.47.0.

Message: using iterator.map(|x| x)

## What it does

Checks for instances of `map(f)` where `f` is the identity function.

## Why is this bad?

It can be written more concisely without the call to `map`.

## Example

```rust,no_run
let x = [1, 2, 3];
let y: Vec<_> = x.iter().map(|x| x).map(|x| 2*x).collect();
```

Use instead:

```rust,no_run
let x = [1, 2, 3];
let y: Vec<_> = x.iter().map(|x| 2*x).collect();
```

Source: [`methods/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/methods/mod.rs#L2398).
