# `std::string::ToString` trait

```rust
pub trait ToString
```

`std::string::ToString`, also `alloc::string::ToString`. Stable since 1.0.0.

A trait for converting a value to a `String`.

This trait is automatically implemented for any type which implements the
[`Display`](../../core/fmt/display-trait.md) trait. As such, `ToString` shouldn't be implemented directly:
[`Display`](../../core/fmt/display-trait.md) should be implemented instead, and you get the `ToString`
implementation for free.

## `to_string`

```rust
fn to_string(&self) -> String
```

Required. Stable since 1.0.0.

Converts the given value to a `String`.

### Examples

```rust
let i = 5;
let five = String::from("5");

assert_eq!(five, i.to_string());
```

### Implementation for `T`

```rust
impl<T: Display + ?Sized> ToString for T
```

Stable since 1.0.0.

#### Panics

In this implementation, the `to_string` method panics
if the `Display` implementation returns an error.
This indicates an incorrect `Display` implementation
since `fmt::Write for String` never returns an error itself.

Source: [`string.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/string.rs#L2942).
