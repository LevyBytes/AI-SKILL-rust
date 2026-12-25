# `std::convert::TryInto` trait

```rust
pub trait TryInto<T>: Sized
```

`std::convert::TryInto`, also `core::convert::TryInto`. Stable since 1.34.0; const is nightly-only: `const_convert`.

An attempted conversion that consumes `self`, which may or may not be
expensive.

Library authors should usually not directly implement this trait,
but should prefer implementing the [`TryFrom`](try-from-trait.md) trait, which offers
greater flexibility and provides an equivalent `TryInto`
implementation for free, thanks to a blanket implementation in the
standard library. For more information on this, see the
documentation for [`Into`](into-trait.md#into).

Prefer using `TryInto` over [`TryFrom`](try-from-trait.md) when specifying trait bounds on a generic function
to ensure that types that only implement `TryInto` can be used as well.

## Implementing `TryInto`

This suffers the same restrictions and reasoning as implementing
[`Into`](into-trait.md#into), see there for details.

## `Error`

```rust
type Error
```

Required. Stable since 1.34.0; const is nightly-only: `const_convert`.

The type returned in the event of a conversion error.

## `try_into`

```rust
fn try_into(self) -> Result<T, Self::Error>
```

Required. Stable since 1.34.0; const is nightly-only: `const_convert`.

Performs the conversion.

Source: [`convert`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/convert/mod.rs#L617).
