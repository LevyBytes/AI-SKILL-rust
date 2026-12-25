# Signed integer types: conversion to an unsigned integer that always succeeds with `cast_unsigned` and `saturating_cast_unsigned`

Written out for `i64`; every other signed type reads its own name there. A line that names types limits what follows to them.

`u64` stands for the unsigned type of the same size.

## `cast_unsigned`

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn cast_unsigned(self) -> u64
```

`impl i64`. Stable since 1.87.0; const since 1.87.0.

Returns the bit pattern of `self` reinterpreted as an unsigned integer of the same size.

This produces the same result as an `as` cast, but ensures that the bit-width remains
the same.

### Examples

```rust
let n = -1i64;

assert_eq!(n.cast_unsigned(), u64::MAX);
```

## `saturating_cast_unsigned`

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn saturating_cast_unsigned(self) -> u64
```

`impl i64`. Nightly-only: `integer_cast_extras`; const is nightly-only: `integer_cast_extras`.

Saturating conversion of `self` to an unsigned integer of the same size.

Negative values are clamped to `0`.

For other kinds of unsigned integer casts, see
[`cast_unsigned`](#cast_unsigned),
[`checked_cast_unsigned`](checked-cast-unsigned-and-strict-cast-unsigned.md#checked_cast_unsigned),
or [`strict_cast_unsigned`](checked-cast-unsigned-and-strict-cast-unsigned.md#strict_cast_unsigned).

### Examples

```rust
#![feature(integer_cast_extras)]
let n = i64::MIN;

assert_eq!(n.saturating_cast_unsigned(), 0u64);
assert_eq!(64i64.saturating_cast_unsigned(), 64u64);
```

Source: [`num`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/mod.rs#L383).
