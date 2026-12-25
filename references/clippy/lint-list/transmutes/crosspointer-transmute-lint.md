# `clippy::crosspointer_transmute` (suspicious)

Group: `clippy::suspicious`. Default level: warn. Added in: pre 1.29.0.

Message: transmutes that have to or from types that are a pointer to the other

## What it does

Checks for transmutes between a type `T` and `*T`.

## Why is this bad?

It's easy to mistakenly transmute between a type and a
pointer to that type.

## Example

```rust,ignore
core::intrinsics::transmute(t) // where the result type is the same as
                               // `*t` or `&t`'s
```

Source: [`transmute/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/transmute/mod.rs#L28).
