# Signed integer types: conversion to an unsigned integer that can fail with `checked_cast_unsigned` and `strict_cast_unsigned`

Written out for `i64`; every other signed type reads its own name there. A line that names types limits what follows to them.

`u64` stands for the unsigned type of the same size.

## `checked_cast_unsigned`

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn checked_cast_unsigned(self) -> Option<u64>
```

`impl i64`. Nightly-only: `integer_cast_extras`; const is nightly-only: `integer_cast_extras`.

Checked conversion of `self` to an unsigned integer of the same size,
returning `None` if `self` is negative.

For other kinds of unsigned integer casts, see
[`cast_unsigned`](cast-unsigned-and-saturating-cast-unsigned.md#cast_unsigned),
[`saturating_cast_unsigned`](cast-unsigned-and-saturating-cast-unsigned.md#saturating_cast_unsigned),
or [`strict_cast_unsigned`](#strict_cast_unsigned).

### Examples

```rust
#![feature(integer_cast_extras)]
let n = i64::MIN;

assert_eq!(n.checked_cast_unsigned(), None);
assert_eq!(64i64.checked_cast_unsigned(), Some(64u64));
```

## `strict_cast_unsigned`

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn strict_cast_unsigned(self) -> u64
```

`impl i64`. Nightly-only: `integer_cast_extras`; const is nightly-only: `integer_cast_extras`.

Strict conversion of `self` to an unsigned integer of the same size,
which panics if `self` is negative.

For other kinds of unsigned integer casts, see
[`cast_unsigned`](cast-unsigned-and-saturating-cast-unsigned.md#cast_unsigned),
[`checked_cast_unsigned`](#checked_cast_unsigned),
or [`saturating_cast_unsigned`](cast-unsigned-and-saturating-cast-unsigned.md#saturating_cast_unsigned).

### Examples

```rust,should_panic
#![feature(integer_cast_extras)]
let _ = i64::MIN.strict_cast_unsigned();
```

Source: [`num`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/mod.rs#L383).
