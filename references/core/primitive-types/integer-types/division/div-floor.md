# Integer types: `div_floor`

Written out for `i64`; every other integer type reads its own name there. A line that names types limits what follows to them.

`u64` stands for the unsigned type of the same size.

## `div_floor`

For the signed types:

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn div_floor(self, rhs: Self) -> Self
```

`impl i64`. Nightly-only: `int_roundings`.

Calculates the quotient of `self` and `rhs`, rounding the result towards negative infinity.

For the unsigned types:

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn div_floor(self, rhs: Self) -> Self
```

`impl u64`. Nightly-only: `int_roundings`.

Calculates the quotient of `self` and `rhs`, rounding the result towards negative infinity.

This is the same as performing `self / rhs` for all unsigned integers.

### Panics

For the signed types:

[Panics for a zero `rhs` and for `MIN` divided by -1, whatever the overflow checks](div-ceil.md#panics).

For the unsigned types:

This function will panic if `rhs` is zero.

### Examples

For the signed types:

```rust
#![feature(int_roundings)]
let a: i64 = 8;
let b = 3;

assert_eq!(a.div_floor(b), 2);
assert_eq!(a.div_floor(-b), -3);
assert_eq!((-a).div_floor(b), -3);
assert_eq!((-a).div_floor(-b), 2);
```

For the unsigned types:

```rust
#![feature(int_roundings)]
assert_eq!(7_u64.div_floor(4), 1);
```

Source: [`num`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/mod.rs#L383).
