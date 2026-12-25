# `std::num::ZeroablePrimitive` trait

```rust
pub unsafe trait ZeroablePrimitive: Sized + Copy
```

`std::num::ZeroablePrimitive`, also `core::num::ZeroablePrimitive`. Nightly-only: `nonzero_internals`.

A marker trait for primitive types which can be zero.

This is an implementation detail for [`NonZero<T>`](non-zero-struct/non-zero-struct.md) which may disappear or be replaced at any time.

## Safety

Types implementing this trait must be primitives that are valid when zeroed.

The associated `Self::NonZeroInner` type must have the same size+align as `Self`,
but with a niche and bit validity making it so the following `transmutes` are sound:

- `Self::NonZeroInner` to `Option<Self::NonZeroInner>`
- `Option<Self::NonZeroInner>` to `Self`

(And, consequently, `Self::NonZeroInner` to `Self`.)

## `NonZeroInner`

```rust
type NonZeroInner: Sized + Copy
```

Required. Nightly-only: `nonzero_internals`.

A type like `Self` but with a niche that includes zero.

Source: [`nonzero.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/nonzero.rs#L34).
