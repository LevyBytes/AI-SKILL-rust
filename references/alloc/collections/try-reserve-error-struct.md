# `std::collections::TryReserveError` struct

```rust
pub struct TryReserveError { /* private fields */ }
```

`std::collections::TryReserveError`, also `alloc::collections::TryReserveError`. Stable since 1.57.0.

The error type for `try_reserve` methods.

## `kind`

```rust
#[must_use]
pub const fn kind(&self) -> TryReserveErrorKind
```

`impl TryReserveError`. Nightly-only: `try_reserve_kind`; const is nightly-only: `const_heap`.

Details about the allocation that caused the error

## `From<TryReserveError>` for `Error`

```rust
impl From<TryReserveError> for Error {
    fn from(_: TryReserveError) -> Error;
}
```

Stable since 1.78.0.

Converts `TryReserveError` to an error with [`ErrorKind::OutOfMemory`](../../core/io/error-kind-enum/error-kind-enum.md).

`TryReserveError` won't be available as the error `source()`,
but this may change in the future.

## Trait implementations

```rust
impl Clone for TryReserveError
impl StructuralPartialEq for TryReserveError
impl PartialEq for TryReserveError
impl Eq for TryReserveError
impl Debug for TryReserveError
impl From<TryReserveErrorKind> for TryReserveError
impl Display for TryReserveError
impl Error for TryReserveError
impl From<TryReserveError> for Error
```

Source: [`collections`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/collections/mod.rs#L71).
