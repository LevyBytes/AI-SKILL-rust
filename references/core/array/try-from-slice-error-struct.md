# `std::array::TryFromSliceError` struct

```rust
pub struct TryFromSliceError(/* private fields */);
```

`std::array::TryFromSliceError`, also `core::array::TryFromSliceError`. Stable since 1.34.0.

The error type returned when a conversion from a slice to an array fails.

## Trait implementations

```rust
impl Debug for TryFromSliceError
impl Copy for TryFromSliceError
impl Clone for TryFromSliceError
impl Display for TryFromSliceError
impl Error for TryFromSliceError
impl From<!> for TryFromSliceError
```

Source: [`array`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/array/mod.rs#L182).
