# `clippy::map_or_identity` (complexity)

Group: `clippy::complexity`. Default level: warn. Added in: 1.97.0.

Message: using an identity function when mapping with `.map_or(|err| ..., |x| x)`

## What it does

Checks the usage of `.map_or(...)` with an identity function for `Option` and `Result` types.

## Why is this bad?

This can be written more concisely by using `unwrap_or()`.

## Example

```rust,no_run
let opt = Some(1);
opt.map_or(42, |v| v);
```

Use instead:

```rust,no_run
let opt = Some(1);
opt.unwrap_or(42);
```

Source: [`methods/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/methods/mod.rs#L2421).
