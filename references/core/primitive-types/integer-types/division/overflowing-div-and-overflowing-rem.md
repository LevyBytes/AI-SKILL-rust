# Integer types: division returning an overflow flag with `overflowing_div` and `overflowing_rem`

Written out for `i64`; every other integer type reads its own name there. A line that names types limits what follows to them.

## `overflowing_div`

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn overflowing_div(self, rhs: Self) -> (Self, bool)
```

`impl i64`. Stable since 1.7.0; const since 1.52.0.

Calculates the divisor when `self` is divided by `rhs`.

For the signed types:

Returns a tuple of the divisor along with a boolean indicating whether an arithmetic overflow would
occur. If an overflow would occur then self is returned.

For the unsigned types:

Returns a tuple of the divisor along with a boolean indicating
whether an arithmetic overflow would occur. Note that for unsigned
integers overflow never occurs, so the second value is always
`false`.

### Panics

This function will panic if `rhs` is zero.

### Examples

For the signed types:

```rust
assert_eq!(5i64.overflowing_div(2), (2, false));
assert_eq!(i64::MIN.overflowing_div(-1), (i64::MIN, true));
```

For the unsigned types:

```rust
assert_eq!(5u64.overflowing_div(2), (2, false));
```

## `overflowing_rem`

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn overflowing_rem(self, rhs: Self) -> (Self, bool)
```

`impl i64`. Stable since 1.7.0; const since 1.52.0.

Calculates the remainder when `self` is divided by `rhs`.

For the signed types:

Returns a tuple of the remainder after dividing along with a boolean indicating whether an
arithmetic overflow would occur. If an overflow would occur then 0 is returned.

For the unsigned types:

Returns a tuple of the remainder after dividing along with a boolean
indicating whether an arithmetic overflow would occur. Note that for
unsigned integers overflow never occurs, so the second value is
always `false`.

### Panics

This function will panic if `rhs` is zero.

### Examples

For the signed types:

```rust
assert_eq!(5i64.overflowing_rem(2), (1, false));
assert_eq!(i64::MIN.overflowing_rem(-1), (0, true));
```

For the unsigned types:

```rust
assert_eq!(5u64.overflowing_rem(2), (1, false));
```

Source: [`num`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/mod.rs#L383).
