# `Saturating` signed integers: testing the sign with `signum`, `is_positive` and `is_negative`

Written out for `i64`; every other signed type reads its own name there. A line that names types limits what follows to them.

## `signum`

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn signum(self) -> Saturating<i64>
```

`impl Saturating<i64>`. Stable since 1.74.0; const since 1.74.0.

Returns a number representing sign of `self`.

 - `0` if the number is zero
 - `1` if the number is positive
 - `-1` if the number is negative

### Examples

```rust
use std::num::Saturating;

assert_eq!(Saturating(10i64).signum(), Saturating(1));
assert_eq!(Saturating(0i64).signum(), Saturating(0));
assert_eq!(Saturating(-10i64).signum(), Saturating(-1));
```

## `is_positive`

```rust
#[must_use]
pub const fn is_positive(self) -> bool
```

`impl Saturating<i64>`. Stable since 1.74.0; const since 1.74.0.

Returns `true` if `self` is positive and `false` if the number is zero or
negative.

### Examples

```rust
use std::num::Saturating;

assert!(Saturating(10i64).is_positive());
assert!(!Saturating(-10i64).is_positive());
```

## `is_negative`

```rust
#[must_use]
pub const fn is_negative(self) -> bool
```

`impl Saturating<i64>`. Stable since 1.74.0; const since 1.74.0.

Returns `true` if `self` is negative and `false` if the number is zero or
positive.

### Examples

```rust
use std::num::Saturating;

assert!(Saturating(-10i64).is_negative());
assert!(!Saturating(10i64).is_negative());
```

Source: [`saturating.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/saturating.rs#L1017).
