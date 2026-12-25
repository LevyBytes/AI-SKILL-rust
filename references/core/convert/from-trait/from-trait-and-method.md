# `std::convert::From` trait, its `from` method and what it implies

## `std::convert::From` trait

```rust
pub trait From<T>: Sized
```

`std::convert::From`, also `core::convert::From`.

Stable since 1.0.0; const is nightly-only: `const_convert`.

Used to do value-to-value conversions while consuming the input value. It is the reciprocal of
[`Into`](../into-trait.md#into).

One should always prefer implementing `From` over [`Into`](../into-trait.md#into)
because implementing `From` automatically provides one with an implementation of [`Into`](../into-trait.md#into)
thanks to the blanket implementation in the standard library.

Only implement [`Into`](../into-trait.md#into) when targeting a version prior to Rust 1.41 and converting to a type
outside the current crate.
`From` was not able to do these types of conversions in earlier versions because of Rust's
orphaning rules.
See [`Into`](../into-trait.md#into) for more details.

Prefer using [`Into`](../into-trait.md#into) over [`From`](#from) when specifying trait bounds on a generic function
to ensure that types that only implement [`Into`](../into-trait.md#into) can be used as well.

The `From` trait is also very useful when performing error handling. When constructing a function
that is capable of failing, the return type will generally be of the form `Result<T, E>`.
`From` simplifies error handling by allowing a function to return a single error type
that encapsulates multiple error types. See the "Examples" section and [the book](../../../book/error-handling/recoverable-and-unrecoverable-errors.md) for more
details.

**Note: This trait must not fail**. The `From` trait is intended for perfect conversions.
If the conversion can fail or is not perfect, use [`TryFrom`](../try-from-trait.md).

### Implementation for `T`

```rust
impl<T> From<T> for T {
    fn from(t: T) -> T;
}
```

Returns the argument unchanged.

### Implementation for `T`

```rust
impl<T> From<T> for T {
    fn from(t: T) -> T;
}
```

Stable since 1.0.0; const is nightly-only: `const_convert`.

Returns the argument unchanged.

## `from`

```rust
#[must_use]
fn from(value: T) -> Self
```

Required. Stable since 1.0.0; const is nightly-only: `const_convert`.

Converts to this type from the input type.

## Generic Implementations

- `From<T> for U` implies [`Into`](../into-trait.md#into)`<U> for T`
- `From` is reflexive, which means that `From<T> for T` is implemented

Source: [`convert`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/convert/mod.rs#L588).
