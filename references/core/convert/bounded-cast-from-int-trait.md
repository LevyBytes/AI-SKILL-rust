# `std::convert::BoundedCastFromInt` trait

```rust
pub trait BoundedCastFromInt<T>: Sized
```

`std::convert::BoundedCastFromInt`, also `core::convert::BoundedCastFromInt`. Nightly-only: `integer_casts`; const is nightly-only: `integer_casts`.

Conversion between integers, wrapping around or saturating at the target type's boundaries.

## `wrapping_cast_from`

```rust
fn wrapping_cast_from(value: T) -> Self
```

Required. Nightly-only: `integer_casts`; const is nightly-only: `integer_casts`.

Converts `value` to this type, wrapping around at the boundary of the type.

## `saturating_cast_from`

```rust
fn saturating_cast_from(value: T) -> Self
```

Required. Nightly-only: `integer_casts`; const is nightly-only: `integer_casts`.

Converts `value` to this type, saturating at the numeric bounds instead of overflowing.

Source: [`num.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/convert/num.rs#L730).
