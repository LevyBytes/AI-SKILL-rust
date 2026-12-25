# `clippy::suspicious_op_assign_impl` (suspicious)

Group: `clippy::suspicious`. Default level: warn. Added in: pre 1.29.0.

Message: suspicious use of operators in impl of OpAssign trait

## What it does

Lints for suspicious operations in impls of OpAssign, e.g.
subtracting elements in an AddAssign impl.

## Why is this bad?

This is probably a typo or copy-and-paste error and not intended.

## Example

```rust,ignore
impl AddAssign for Foo {
    fn add_assign(&mut self, other: Foo) {
        *self = *self - other;
    }
}
```

Source: [`suspicious_trait_impl.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/suspicious_trait_impl.rs#L33).
