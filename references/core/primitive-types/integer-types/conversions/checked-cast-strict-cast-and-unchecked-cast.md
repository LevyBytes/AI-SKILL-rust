# Integer types: conversion to any integer type that must fit with `checked_cast`, `strict_cast` and `unchecked_cast`

Written out for `i64`; every other integer type reads its own name there. A line that names types limits what follows to them.

## `checked_cast`

```rust
#[must_use = "this returns the cast result and does not modify the original"]
pub const fn checked_cast<T: CheckedCastFromInt<Self>>(self) -> Option<T>
```

`impl i64`. Nightly-only: `integer_casts`; const is nightly-only: `integer_casts`.

Converts `self` to the target integer type, returning `None` if the value
is not representable by the target type.

### Examples

For the signed types:

```rust
#![feature(integer_casts)]
assert_eq!(Some(42u8), 42i64.checked_cast());
assert_eq!((-42i64).checked_cast::<u8>(), None);
```

For the unsigned types:

```rust
#![feature(integer_casts)]
assert_eq!(Some(42u8), 42u64.checked_cast());
assert_eq!(128u64.checked_cast::<i8>(), None);
```

## `strict_cast`

```rust
#[must_use = "this returns the cast result and does not modify the original"]
pub const fn strict_cast<T: CheckedCastFromInt<Self>>(self) -> T
```

`impl i64`. Nightly-only: `integer_casts`; const is nightly-only: `integer_casts`.

Converts `self` to the target integer type, panicking if the value
is not representable by the target type.

### Panics

This function will panic if the value is not representable by the target type.

### Examples

```rust
#![feature(integer_casts)]
assert_eq!(42u8, 42i64.strict_cast());
```

The following will panic:

For the signed types:

```rust,should_panic
#![feature(integer_casts)]
let _ = (-42i64).strict_cast::<u8>();
```

For the unsigned types:

```rust,should_panic
#![feature(integer_casts)]
let _ = 128u64.strict_cast::<i8>();
```

## `unchecked_cast`

```rust
#[must_use = "this returns the cast result and does not modify the original"]
pub const unsafe fn unchecked_cast<T: CheckedCastFromInt<Self>>(self) -> T
```

`impl i64`. Nightly-only: `integer_casts`; const is nightly-only: `integer_casts`.

Converts `self` to the target integer type, assuming the value is
representable by the target type.

### Safety

This results in undefined behavior if the integer value of `self` is bigger than `T::MAX`,
or smaller than `T::MIN`, where `T` is the target type.

Source: [`num`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/mod.rs#L383).
