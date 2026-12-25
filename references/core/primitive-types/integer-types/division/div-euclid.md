# Integer types: `div_euclid`

Written out for `i64`; every other integer type reads its own name there. A line that names types limits what follows to them.

`u64` stands for the unsigned type of the same size.

## `div_euclid`

For the signed types:

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn div_euclid(self, rhs: Self) -> Self
```

`impl i64`. Stable since 1.38.0; const since 1.52.0.

Calculates the quotient of Euclidean division of `self` by `rhs`.

This computes the integer `q` such that `self = q * rhs + r`, with
`r = self.rem_euclid(rhs)` and `0 <= r < abs(rhs)`.

In other words, the result is `self / rhs` rounded to the integer `q`
such that `self >= q * rhs`.
If `self > 0`, this is equal to rounding towards zero (the default in Rust);
if `self < 0`, this is equal to rounding away from zero (towards +/- infinity).
If `rhs > 0`, this is equal to rounding towards -infinity;
if `rhs < 0`, this is equal to rounding towards +infinity.

For the unsigned types:

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn div_euclid(self, rhs: Self) -> Self
```

`impl u64`. Stable since 1.38.0; const since 1.52.0.

Performs Euclidean division.

Since, for the positive integers, all common
definitions of division are equal, this
is exactly equal to `self / rhs`.

### Panics

For the signed types:

[Panics for a zero `rhs` and for `MIN` divided by -1, whatever the overflow checks](div-ceil.md#panics).

For the unsigned types:

This function will panic if `rhs` is zero.

### Examples

For the signed types:

```rust
let a: i64 = 7; // or any other integer type
let b = 4;

assert_eq!(a.div_euclid(b), 1); // 7 >= 4 * 1
assert_eq!(a.div_euclid(-b), -1); // 7 >= -4 * -1
assert_eq!((-a).div_euclid(b), -2); // -7 >= 4 * -2
assert_eq!((-a).div_euclid(-b), 2); // -7 >= -4 * 2
```

For the unsigned types:

```rust
assert_eq!(7u64.div_euclid(4), 1); // or any other integer type
```

Source: [`num`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/mod.rs#L383).
