# Integer types: `checked_next_multiple_of`

Written out for `i64`; every other integer type reads its own name there. A line that names types limits what follows to them.

## `checked_next_multiple_of`

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn checked_next_multiple_of(self, rhs: Self) -> Option<Self>
```

For the signed types:

`impl i64`. Nightly-only: `int_roundings`.

For the unsigned types:

`impl u64`. Stable since 1.73.0; const since 1.73.0.

For the signed types:

If `rhs` is positive, calculates the smallest value greater than or
equal to `self` that is a multiple of `rhs`. If `rhs` is negative,
calculates the largest value less than or equal to `self` that is a
multiple of `rhs`. Returns `None` if `rhs` is zero or the operation
would result in overflow.

For the unsigned types:

Calculates the smallest value greater than or equal to `self` that
is a multiple of `rhs`. Returns `None` if `rhs` is zero or the
operation would result in overflow.

### Examples

For the signed types:

```rust
#![feature(int_roundings)]
assert_eq!(16_i64.checked_next_multiple_of(8), Some(16));
assert_eq!(23_i64.checked_next_multiple_of(8), Some(24));
assert_eq!(16_i64.checked_next_multiple_of(-8), Some(16));
assert_eq!(23_i64.checked_next_multiple_of(-8), Some(16));
assert_eq!((-16_i64).checked_next_multiple_of(8), Some(-16));
assert_eq!((-23_i64).checked_next_multiple_of(8), Some(-16));
assert_eq!((-16_i64).checked_next_multiple_of(-8), Some(-16));
assert_eq!((-23_i64).checked_next_multiple_of(-8), Some(-24));
assert_eq!(1_i64.checked_next_multiple_of(0), None);
assert_eq!(i64::MAX.checked_next_multiple_of(2), None);
```

For the unsigned types:

```rust
assert_eq!(16_u64.checked_next_multiple_of(8), Some(16));
assert_eq!(23_u64.checked_next_multiple_of(8), Some(24));
assert_eq!(1_u64.checked_next_multiple_of(0), None);
assert_eq!(u64::MAX.checked_next_multiple_of(2), None);
```

Source: [`num`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/mod.rs#L383).
