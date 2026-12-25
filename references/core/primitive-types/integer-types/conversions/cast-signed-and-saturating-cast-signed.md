# Unsigned integer types: conversion to a signed integer that always succeeds with `cast_signed` and `saturating_cast_signed`

Written out for `u64`; every other unsigned type reads its own name there. A line that names types limits what follows to them.

`i64` stands for the signed type of the same size.

## `cast_signed`

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn cast_signed(self) -> i64
```

`impl u64`. Stable since 1.87.0; const since 1.87.0.

Returns the bit pattern of `self` reinterpreted as a signed integer of the same size.

This produces the same result as an `as` cast, but ensures that the bit-width remains
the same.

### Examples

```rust
let n = u64::MAX;

assert_eq!(n.cast_signed(), -1i64);
```

## `saturating_cast_signed`

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn saturating_cast_signed(self) -> i64
```

`impl u64`. Nightly-only: `integer_cast_extras`; const is nightly-only: `integer_cast_extras`.

Saturating conversion of `self` to a signed integer of the same size.

The signed integer's maximum value is returned if `self` is larger
than the maximum positive value representable by the signed integer.

For other kinds of signed integer casts, see
[`cast_signed`](#cast_signed),
[`checked_cast_signed`](checked-cast-signed-and-strict-cast-signed.md#checked_cast_signed),
or [`strict_cast_signed`](checked-cast-signed-and-strict-cast-signed.md#strict_cast_signed).

### Examples

```rust
#![feature(integer_cast_extras)]
let n = u64::MAX;

assert_eq!(n.saturating_cast_signed(), i64::MAX);
assert_eq!(64u64.saturating_cast_signed(), 64i64);
```

Source: [`num`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/mod.rs#L590).
