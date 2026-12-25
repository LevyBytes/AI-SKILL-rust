# `clippy::some_filter` (complexity)

Group: `clippy::complexity`. Default level: warn. Added in: 1.97.0.

Message: using `Some(x).filter(|_| predicate)`, which is more succinctly expressed as `predicate.then(x)`

## What it does

Checks for usage of `Some(x).filter(|_| predicate)`.

## Why is this bad?

Readability, this can be written more concisely as `predicate.then_some(x)`.

## Example

```rust,no_run
let x = false;
Some(0).filter(|_| x);
```

Use instead:

```rust,no_run
let x = false;
x.then_some(0);
```

Source: [`methods/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/methods/mod.rs#L3694).
