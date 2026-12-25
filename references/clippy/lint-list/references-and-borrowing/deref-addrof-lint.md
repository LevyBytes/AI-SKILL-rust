# `clippy::deref_addrof` (complexity)

Group: `clippy::complexity`. Default level: warn. Added in: pre 1.29.0.

Message: use of `*&` or `*&mut` in an expression

## What it does

Checks for usage of `*&` and `*&mut` in expressions.

## Why is this bad?

Immediately dereferencing a reference is no-op and
makes the code less clear.

## Known problems

Multiple dereference/addrof pairs are not handled so
the suggested fix for `x = **&&y` is `x = *&y`, which is still incorrect.

## Example

```rust,ignore
let a = f(*&mut b);
let c = *&d;
```

Use instead:

```rust,ignore
let a = f(b);
let c = d;
```

Source: [`reference.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/reference.rs#L9).
