# Integer types: conversion to any integer type that always succeeds with `saturating_cast` and `wrapping_cast`

Written out for `i64`; every other integer type reads its own name there. A line that names types limits what follows to them.

## `saturating_cast`

```rust
#[must_use = "this returns the cast result and does not modify the original"]
pub const fn saturating_cast<T: BoundedCastFromInt<Self>>(self) -> T
```

`impl i64`. Nightly-only: `integer_casts`; const is nightly-only: `integer_casts`.

Converts `self` to the target integer type, saturating at the numeric
bounds instead of overflowing.

### Examples

For the signed types:

```rust
#![feature(integer_casts)]
assert_eq!(i8::MAX, i64::MAX.saturating_cast());
assert_eq!(i8::MIN, i64::MIN.saturating_cast());
assert_eq!(42u8, 42i64.saturating_cast());
assert_eq!(0u8, (-42i64).saturating_cast());
```

For the unsigned types:

```rust
#![feature(integer_casts)]
assert_eq!(255u8, u64::MAX.saturating_cast());
assert_eq!(127i8, u64::MAX.saturating_cast());
assert_eq!(42i8, 42u64.saturating_cast());
```

## `wrapping_cast`

```rust
#[must_use = "this returns the cast result and does not modify the original"]
pub const fn wrapping_cast<T: BoundedCastFromInt<Self>>(self) -> T
```

`impl i64`. Nightly-only: `integer_casts`; const is nightly-only: `integer_casts`.

Converts `self` to the target integer type, wrapping around at the
boundary of the target type.

### Examples

For the signed types:

```rust
#![feature(integer_casts)]
assert_eq!(i64::MAX as i8, i64::MAX.wrapping_cast());
assert_eq!(i64::MIN as i8, i64::MIN.wrapping_cast());
assert_eq!(42u8, 42i64.wrapping_cast());
assert_eq!(u8::MAX - 41, (-42i64).wrapping_cast());
```

For the unsigned types:

```rust
#![feature(integer_casts)]
assert_eq!(255u8, u64::MAX.wrapping_cast());
assert_eq!(42i8, 42u64.wrapping_cast());
assert_eq!(u64::MAX as i8, u64::MAX.wrapping_cast());
```

Source: [`num`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/mod.rs#L383).
