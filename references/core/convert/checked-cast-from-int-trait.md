# `std::convert::CheckedCastFromInt` trait

```rust
pub trait CheckedCastFromInt<T>: Sized
```

`std::convert::CheckedCastFromInt`, also `core::convert::CheckedCastFromInt`. Nightly-only: `integer_casts`; const is nightly-only: `integer_casts`.

Fallible conversion between integers.

## `checked_cast_from`

```rust
fn checked_cast_from(value: T) -> Option<Self>
```

Required. Nightly-only: `integer_casts`; const is nightly-only: `integer_casts`.

Converts `value` to this type, returning `None` if overflow would have occurred.

## `unchecked_cast_from`

```rust
unsafe fn unchecked_cast_from(value: T) -> Self
```

Required. Nightly-only: `integer_casts`; const is nightly-only: `integer_casts`.

Converts `value` to this type, assuming overflow cannot occur.

### Safety

This results in undefined behavior when `value` will overflow when
converted to this type.

## `strict_cast_from`

```rust
fn strict_cast_from(value: T) -> Self
```

Required. Nightly-only: `integer_casts`; const is nightly-only: `integer_casts`.

Converts `value` to this type, panicking on overflow.

### Panics

This function will always panic on overflow, regardless of whether overflow checks are enabled.

Source: [`num.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/convert/num.rs#L743).
