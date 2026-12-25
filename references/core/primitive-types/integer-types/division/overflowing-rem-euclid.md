# Integer types: `overflowing_rem_euclid`

Written out for `i64`; every other integer type reads its own name there. A line that names types limits what follows to them.

## `overflowing_rem_euclid`

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn overflowing_rem_euclid(self, rhs: Self) -> (Self, bool)
```

`impl i64`. Stable since 1.38.0; const since 1.52.0.

For the signed types:

Overflowing Euclidean remainder. Calculates `self.rem_euclid(rhs)`.

For the unsigned types:

Calculates the remainder `self.rem_euclid(rhs)` as if by Euclidean division.

For the signed types:

Returns a tuple of the remainder after dividing along with a boolean indicating whether an
arithmetic overflow would occur. If an overflow would occur then 0 is returned.

For the unsigned types:

Returns a tuple of the modulo after dividing along with a boolean
indicating whether an arithmetic overflow would occur. Note that for
unsigned integers overflow never occurs, so the second value is
always `false`.
Since, for the positive integers, all common
definitions of division are equal, this operation
is exactly equal to `self.overflowing_rem(rhs)`.

### Panics

This function will panic if `rhs` is zero.

### Examples

For the signed types:

```rust
assert_eq!(5i64.overflowing_rem_euclid(2), (1, false));
assert_eq!(i64::MIN.overflowing_rem_euclid(-1), (0, true));
```

For the unsigned types:

```rust
assert_eq!(5u64.overflowing_rem_euclid(2), (1, false));
```

Source: [`num`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/mod.rs#L383).
