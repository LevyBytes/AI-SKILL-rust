# `std::str::ParseBoolError` struct

```rust
#[non_exhaustive]
pub struct ParseBoolError;
```

`std::str::ParseBoolError`, also `core::str::ParseBoolError`. Stable since 1.0.0.

An error returned when parsing a `bool` using [`from_str`](from-str-and-err.md#from_str) fails

## Trait implementations

```rust
impl Debug for ParseBoolError
impl Clone for ParseBoolError
impl StructuralPartialEq for ParseBoolError
impl PartialEq for ParseBoolError
impl Eq for ParseBoolError
impl Display for ParseBoolError
impl Error for ParseBoolError
```

Source: [`error.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/str/error.rs#L135).
