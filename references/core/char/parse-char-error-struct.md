# `std::char::ParseCharError` struct

```rust
pub struct ParseCharError { /* private fields */ }
```

`std::char::ParseCharError`, also `core::char::ParseCharError`. Stable since 1.20.0.

An error which can be returned when parsing a char.

This `struct` is created when using the [`char::from_str`](../str/from-str-trait.md) method.

## Trait implementations

```rust
impl Clone for ParseCharError
impl Debug for ParseCharError
impl StructuralPartialEq for ParseCharError
impl PartialEq for ParseCharError
impl Eq for ParseCharError
impl Error for ParseCharError
impl Display for ParseCharError
```

Source: [`convert.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/char/convert.rs#L239).
