# Integer types: `next_multiple_of`

Written out for `i64`; every other integer type reads its own name there. A line that names types limits what follows to them.

## `next_multiple_of`

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn next_multiple_of(self, rhs: Self) -> Self
```

For the signed types:

`impl i64`. Nightly-only: `int_roundings`.

For the unsigned types:

`impl u64`. Stable since 1.73.0; const since 1.73.0.

For the signed types:

If `rhs` is positive, calculates the smallest value greater than or
equal to `self` that is a multiple of `rhs`. If `rhs` is negative,
calculates the largest value less than or equal to `self` that is a
multiple of `rhs`.

For the unsigned types:

Calculates the smallest value greater than or equal to `self` that
is a multiple of `rhs`.

### Panics

This function will panic if `rhs` is zero.

#### Overflow behavior

On overflow, this function will panic if overflow checks are enabled (default in debug
mode) and wrap if overflow checks are disabled (default in release mode).

### Examples

For the signed types:

```rust
#![feature(int_roundings)]
assert_eq!(16_i64.next_multiple_of(8), 16);
assert_eq!(23_i64.next_multiple_of(8), 24);
assert_eq!(16_i64.next_multiple_of(-8), 16);
assert_eq!(23_i64.next_multiple_of(-8), 16);
assert_eq!((-16_i64).next_multiple_of(8), -16);
assert_eq!((-23_i64).next_multiple_of(8), -16);
assert_eq!((-16_i64).next_multiple_of(-8), -16);
assert_eq!((-23_i64).next_multiple_of(-8), -24);
```

For the unsigned types:

```rust
assert_eq!(16_u64.next_multiple_of(8), 16);
assert_eq!(23_u64.next_multiple_of(8), 24);
```

Source: [`num`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/mod.rs#L383).
