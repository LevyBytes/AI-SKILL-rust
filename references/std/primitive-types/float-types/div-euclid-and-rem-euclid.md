# Float types: `div_euclid` and `rem_euclid`

Written out for `f64`; `f32` reads its own name there. A line that names types limits what follows to them.

## `div_euclid`

```rust
#[must_use = "method returns a new number and does not mutate the original value"]
pub fn div_euclid(self, rhs: f64) -> f64
```

`impl f64`. Stable since 1.38.0.

Calculates Euclidean division, the matching method for `rem_euclid`.

This computes the integer `n` such that
`self = n * rhs + self.rem_euclid(rhs)`.
In other words, the result is `self / rhs` rounded to the integer `n`
such that `self >= n * rhs`.

### Precision

The result of this operation is guaranteed to be the rounded
infinite-precision result.

### Examples

```rust
let a: f64 = 7.0;
let b = 4.0;
assert_eq!(a.div_euclid(b), 1.0); // 7.0 > 4.0 * 1.0
assert_eq!((-a).div_euclid(b), -2.0); // -7.0 >= 4.0 * -2.0
assert_eq!(a.div_euclid(-b), -1.0); // 7.0 >= -4.0 * -1.0
assert_eq!((-a).div_euclid(-b), 2.0); // -7.0 >= -4.0 * 2.0
```

## `rem_euclid`

```rust
#[must_use = "method returns a new number and does not mutate the original value"]
pub fn rem_euclid(self, rhs: f64) -> f64
```

`impl f64`. Stable since 1.38.0.

Calculates the least nonnegative remainder of `self` when divided by
`rhs`.

In particular, the return value `r` satisfies `0.0 <= r < rhs.abs()` in
most cases. However, due to a floating point round-off error it can
result in `r == rhs.abs()`, violating the mathematical definition, if
`self` is much smaller than `rhs.abs()` in magnitude and `self < 0.0`.
This result is not an element of the function's codomain, but it is the
closest floating point number in the real numbers and thus fulfills the
property `self == self.div_euclid(rhs) * rhs + self.rem_euclid(rhs)`
approximately.

### Precision

The result of this operation is guaranteed to be the rounded
infinite-precision result.

### Examples

```rust
let a: f64 = 7.0;
let b = 4.0;
assert_eq!(a.rem_euclid(b), 3.0);
assert_eq!((-a).rem_euclid(b), 1.0);
assert_eq!(a.rem_euclid(-b), 3.0);
assert_eq!((-a).rem_euclid(-b), 1.0);
// limitation due to round-off error
assert!((-f64::EPSILON).rem_euclid(3.0) != 0.0);
```

Source: [`f32.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/num/f32.rs#L258), [`f64.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/num/f64.rs#L258).
