# `clippy::partialeq_ne_impl` (complexity)

Group: `clippy::complexity`. Default level: warn. Added in: pre 1.29.0.

Message: re-implementing `PartialEq::ne`

## What it does

Checks for manual re-implementations of `PartialEq::ne`.

## Why is this bad?

`PartialEq::ne` is required to always return the
negated result of `PartialEq::eq`, which is exactly what the default
implementation does. Therefore, there should never be any need to
re-implement it.

## Example

```rust,no_run
struct Foo;

impl PartialEq for Foo {
    fn eq(&self, other: &Foo) -> bool { true }
    fn ne(&self, other: &Foo) -> bool { !(self == other) }
}
```

Source: [`partialeq_ne_impl.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/partialeq_ne_impl.rs#L6).
