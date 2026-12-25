# `clippy::same_name_method` (restriction)

Group: `clippy::restriction`. Default level: allow. Added in: 1.57.0.

Message: two method with same name

## What it does

It lints if a struct has two methods with the same name:
one from a trait, another not from a trait.

## Why restrict this?

Confusing.

## Example

```rust,no_run
trait T {
    fn foo(&self) {}
}

struct S;

impl T for S {
    fn foo(&self) {}
}

impl S {
    fn foo(&self) {}
}
```

Source: [`same_name_method.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/same_name_method.rs#L11).
