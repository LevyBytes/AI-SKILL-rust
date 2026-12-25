# `clippy::suspicious_arithmetic_impl` (suspicious)

Group: `clippy::suspicious`. Default level: warn. Added in: pre 1.29.0.

Message: suspicious use of operators in impl of arithmetic trait

## What it does

Lints for suspicious operations in impls of arithmetic operators, e.g.
subtracting elements in an Add impl.

## Why is this bad?

This is probably a typo or copy-and-paste error and not intended.

## Example

```rust,ignore
impl Add for Foo {
    type Output = Foo;

    fn add(self, other: Foo) -> Foo {
        Foo(self.0 - other.0)
    }
}
```

Source: [`suspicious_trait_impl.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/suspicious_trait_impl.rs#L9).
