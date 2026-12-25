# `clippy::fallible_impl_from` (nursery)

Group: `clippy::nursery`. Default level: allow. Added in: pre 1.29.0.

Message: Warn on impls of `From<..>` that contain `panic!()` or `unwrap()`

## What it does

Checks for impls of `From<..>` that contain `panic!()` or `unwrap()`

## Why is this bad?

`TryFrom` should be used if there's a possibility of failure.

## Example

```rust,no_run
struct Foo(i32);

impl From<String> for Foo {
    fn from(s: String) -> Self {
        Foo(s.parse().unwrap())
    }
}
```

Use instead:

```rust,no_run
struct Foo(i32);

impl TryFrom<String> for Foo {
    type Error = ();
    fn try_from(s: String) -> Result<Self, Self::Error> {
        if let Ok(parsed) = s.parse() {
            Ok(Foo(parsed))
        } else {
            Err(())
        }
    }
}
```

Source: [`fallible_impl_from.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/fallible_impl_from.rs#L10).
