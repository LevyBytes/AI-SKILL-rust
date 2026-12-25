# `Wrapping` signed integers: testing the sign with `signum`, `is_positive` and `is_negative`

Written out for `i64`; every other signed type reads its own name there. A line that names types limits what follows to them.

## `signum`

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub fn signum(self) -> Wrapping<i64>
```

`impl Wrapping<i64>`. Nightly-only: `wrapping_int_impl`.

Returns a number representing sign of `self`.

 - `0` if the number is zero
 - `1` if the number is positive
 - `-1` if the number is negative

### Examples

Basic usage:

```rust
#![feature(wrapping_int_impl)]
use std::num::Wrapping;

assert_eq!(Wrapping(10i64).signum(), Wrapping(1));
assert_eq!(Wrapping(0i64).signum(), Wrapping(0));
assert_eq!(Wrapping(-10i64).signum(), Wrapping(-1));
```

## `is_positive`

```rust
#[must_use]
pub const fn is_positive(self) -> bool
```

`impl Wrapping<i64>`. Nightly-only: `wrapping_int_impl`.

Returns `true` if `self` is positive and `false` if the number is zero or
negative.

### Examples

Basic usage:

```rust
#![feature(wrapping_int_impl)]
use std::num::Wrapping;

assert!(Wrapping(10i64).is_positive());
assert!(!Wrapping(-10i64).is_positive());
```

## `is_negative`

```rust
#[must_use]
pub const fn is_negative(self) -> bool
```

`impl Wrapping<i64>`. Nightly-only: `wrapping_int_impl`.

Returns `true` if `self` is negative and `false` if the number is zero or
positive.

### Examples

Basic usage:

```rust
#![feature(wrapping_int_impl)]
use std::num::Wrapping;

assert!(Wrapping(-10i64).is_negative());
assert!(!Wrapping(10i64).is_negative());
```

Source: [`wrapping.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/wrapping.rs#L1066).
