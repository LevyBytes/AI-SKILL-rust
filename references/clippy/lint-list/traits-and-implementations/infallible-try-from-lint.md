# `clippy::infallible_try_from` (suspicious)

Group: `clippy::suspicious`. Default level: warn. Added in: 1.89.0.

Message: TryFrom with infallible Error type

## What it does

Finds manual impls of `TryFrom` with infallible error types.

## Why is this bad?

Infallible conversions should be implemented via `From` with the blanket conversion.

## Example

```rust,no_run
use std::convert::Infallible;
struct MyStruct(i16);
impl TryFrom<i16> for MyStruct {
    type Error = Infallible;
    fn try_from(other: i16) -> Result<Self, Infallible> {
        Ok(Self(other.into()))
    }
}
```

Use instead:

```rust,no_run
struct MyStruct(i16);
impl From<i16> for MyStruct {
    fn from(other: i16) -> Self {
        Self(other)
    }
}
```

Source: [`infallible_try_from.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/infallible_try_from.rs#L8).
