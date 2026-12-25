# `std::char::CharTryFromError` and `TryFromCharError` structs

## `CharTryFromError` struct

```rust
pub struct CharTryFromError(/* private fields */);
```

`std::char::CharTryFromError`, also `core::char::CharTryFromError`. Stable since 1.34.0.

The error type returned when a conversion from [`u32`](../primitive-types/integer-types/unsigned-types.md) to [`char`](../primitive-types/char-type/char-type.md) fails.

This `struct` is created by the [`char::try_from<u32>`](../primitive-types/char-type/char-type.md) method.
See its documentation for more.

### Trait implementations

```rust
impl Error for CharTryFromError
impl Copy for CharTryFromError
impl Clone for CharTryFromError
impl Debug for CharTryFromError
impl StructuralPartialEq for CharTryFromError
impl PartialEq for CharTryFromError
impl Eq for CharTryFromError
impl Display for CharTryFromError
```

## `TryFromCharError` struct

```rust
pub struct TryFromCharError(/* private fields */);
```

`std::char::TryFromCharError`, also `core::char::TryFromCharError`. Stable since 1.59.0.

The error type returned when a checked char conversion fails.

### Trait implementations

```rust
impl Debug for TryFromCharError
impl Copy for TryFromCharError
impl Clone for TryFromCharError
impl StructuralPartialEq for TryFromCharError
impl PartialEq for TryFromCharError
impl Eq for TryFromCharError
impl Display for TryFromCharError
impl Error for TryFromCharError
```

Source: [`convert.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/char/convert.rs#L318), [`char`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/char/mod.rs).
