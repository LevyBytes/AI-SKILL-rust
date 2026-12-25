# Unsigned integer types: conversion to a signed integer that can fail with `checked_cast_signed` and `strict_cast_signed`

Written out for `u64`; every other unsigned type reads its own name there. A line that names types limits what follows to them.

`i64` stands for the signed type of the same size.

## `checked_cast_signed`

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn checked_cast_signed(self) -> Option<i64>
```

`impl u64`. Nightly-only: `integer_cast_extras`; const is nightly-only: `integer_cast_extras`.

Checked conversion of `self` to a signed integer of the same size,
returning `None` if `self` is larger than the signed integer's
maximum value.

For other kinds of signed integer casts, see
[`cast_signed`](cast-signed-and-saturating-cast-signed.md#cast_signed),
[`saturating_cast_signed`](cast-signed-and-saturating-cast-signed.md#saturating_cast_signed),
or [`strict_cast_signed`](#strict_cast_signed).

### Examples

```rust
#![feature(integer_cast_extras)]
let n = u64::MAX;

assert_eq!(n.checked_cast_signed(), None);
assert_eq!(64u64.checked_cast_signed(), Some(64i64));
```

## `strict_cast_signed`

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn strict_cast_signed(self) -> i64
```

`impl u64`. Nightly-only: `integer_cast_extras`; const is nightly-only: `integer_cast_extras`.

Strict conversion of `self` to a signed integer of the same size,
which panics if `self` is larger than the signed integer's maximum
value.

For other kinds of signed integer casts, see
[`cast_signed`](cast-signed-and-saturating-cast-signed.md#cast_signed),
[`checked_cast_signed`](#checked_cast_signed),
or [`saturating_cast_signed`](cast-signed-and-saturating-cast-signed.md#saturating_cast_signed).

### Examples

```rust,should_panic
#![feature(integer_cast_extras)]
let _ = u64::MAX.strict_cast_signed();
```

Source: [`num`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/mod.rs#L590).
