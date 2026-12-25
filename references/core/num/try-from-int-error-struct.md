# `std::num::TryFromIntError` struct

```rust
pub struct TryFromIntError(/* private fields */);
```

`std::num::TryFromIntError`, also `core::num::TryFromIntError`. Stable since 1.34.0.

The error type returned when a checked integral type conversion fails.

## `kind`

```rust
#[must_use]
pub const fn kind(&self) -> &IntErrorKind
```

`impl TryFromIntError`. Nightly-only: `try_from_int_error_kind`.

Outputs the detailed cause of converting an integer failing.

## Trait implementations

```rust
impl Debug for TryFromIntError
impl Copy for TryFromIntError
impl Clone for TryFromIntError
impl StructuralPartialEq for TryFromIntError
impl PartialEq for TryFromIntError
impl Eq for TryFromIntError
impl Display for TryFromIntError
impl Error for TryFromIntError
impl From<!> for TryFromIntError
```

Source: [`error.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/error.rs#L9).
