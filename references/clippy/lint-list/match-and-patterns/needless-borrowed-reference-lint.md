# `clippy::needless_borrowed_reference` (complexity)

Group: `clippy::complexity`. Default level: warn. Added in: pre 1.29.0.

Message: destructuring a reference and borrowing the inner value

## What it does

Checks for bindings that needlessly destructure a reference and borrow the inner
value with `&ref`.

## Why is this bad?

This pattern has no effect in almost all cases.

## Example

```rust,no_run
let mut v = Vec::<String>::new();
v.iter_mut().filter(|&ref a| a.is_empty());

if let &[ref first, ref second] = v.as_slice() {}
```

Use instead:

```rust,no_run
let mut v = Vec::<String>::new();
v.iter_mut().filter(|a| a.is_empty());

if let [first, second] = v.as_slice() {}
```

Source: [`needless_borrowed_ref.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/needless_borrowed_ref.rs#L6).
